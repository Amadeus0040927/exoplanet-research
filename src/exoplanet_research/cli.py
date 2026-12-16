"""CLI runner for NASA TESS Exoplanet Research Pipeline."""

from __future__ import annotations

import argparse
import json
import random
import time
import warnings
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import lightkurve as lk
import pandas as pd

from .catalogs import KnownCatalogs, download_and_read_fits_lc, fetch_sector_lc_entries
from .deep_vet import (
    check_exofop_live,
    check_gaia_dr3_companions,
    check_simbad,
    find_nearby_tic_stars,
    run_tpf_difference_image,
    scan_all_sectors_for_repeats,
)
from .detector import TransitCandidate, detect_single_transits
from .plotting import plot_candidate_report

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RESULTS_DIR = PROJECT_ROOT / "results"


# Classic real single-transit exoplanet benchmarks discovered in NASA TESS data:
# 1. TOI-2180 b (TIC 298663873, Sector 19): famous 24-hr single transit found by citizen scientist Tom Jacobs (P=260.8d, Rp=1.01 Rj)
# 2. TOI-4562 b (TIC 349576261, Sector 28): long-period eccentric giant (P=225.1d, Rp=1.12 Rj, dur~5.5 hr)
BENCHMARKS = [
    {"name": "TOI-2180 b (Citizen Scientist Single-Transit Discovery)", "tic_id": 298663873, "sector": 19},
    {"name": "TOI-4562 b (Long-Period P=225d Giant)", "tic_id": 349576261, "sector": 29},
]


def cmd_calibrate(args: argparse.Namespace) -> None:
    warnings.filterwarnings("ignore")
    out_dir = RESULTS_DIR / "calibration"
    out_dir.mkdir(parents=True, exist_ok=True)
    cats = KnownCatalogs(DATA_DIR)

    print("=== Calibrating Single-Transit Detector on Real NASA TESS Planets ===")
    tic_ids = [b["tic_id"] for b in BENCHMARKS]
    tic_params = cats.get_tic_params(tic_ids)

    summary = []
    for bm in BENCHMARKS:
        tic = bm["tic_id"]
        sec = bm["sector"]
        print(f"\n[Benchmark] {bm['name']} | TIC {tic} (Sector {sec})")
        sr = lk.search_lightcurve(f"TIC {tic}", author="SPOC", sector=sec)
        # Pick 120s SPOC cadence if multiple exist
        idx = 0
        for i in range(len(sr)):
            exp = float(sr[i].exptime[0].value) if hasattr(sr[i].exptime[0], "value") else float(sr[i].exptime[0])
            if 100 <= exp <= 150:
                idx = i
                break
        lc = sr[idx].download()
        cands, diag = detect_single_transits(lc, tic_id=tic, sector=sec, stellar_params=tic_params.get(tic))
        print(f"  LC status={diag['status']}, points={diag['n_points']}, scatter={diag['lc_scatter_ppm']:.0f} ppm")
        print(f"  Detected candidates: {len(cands)}")
        for rank, c in enumerate(cands[:2], start=1):
            rp_s = f"{c.r_planet_rearth:.1f} Re ({c.r_planet_rjup:.2f} Rj)" if c.r_planet_rearth else "N/A"
            p_s = f"{c.est_period_days:.0f} d" if c.est_period_days else "N/A"
            print(
                f"    #{rank} [{c.tier}] score={c.score:.1f} t0={c.t0_btjd:.4f} BTJD | "
                f"depth={c.depth_ppm:.0f} ppm | dur={c.duration_hr:.2f} hr | "
                f"SNR_red={c.snr_red:.1f} | SNR_white={c.snr_white:.1f} | "
                f"flat={c.flat_ratio:.2f} | Rp~{rp_s} | Pest~{p_s} | flags={c.flags}"
            )
            png_path = out_dir / f"cal_TIC{tic}_S{sec}_rank{rank}.png"
            plot_candidate_report(c, diag, png_path, title_prefix=f"CALIBRATION ({bm['name'].split('(')[0].strip()})")
            print(f"    -> Plot saved: {png_path}")
            summary.append({"benchmark": bm["name"], **c.to_dict(), "plot": str(png_path)})

    (out_dir / "calibration_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"\nCalibration complete. Summary written to {out_dir / 'calibration_summary.json'}")


def _extract_meta_stellar_params(lc: Any) -> dict[str, Any]:
    """Extract TIC stellar parameters directly from the TESS SPOC FITS header (zero extra API calls)."""
    meta = getattr(lc, "meta", {}) or {}

    def _get_f(key: str) -> float | None:
        v = meta.get(key)
        if v is None:
            return None
        try:
            fv = float(v)
            return fv if fv == fv else None  # NaN check
        except (TypeError, ValueError):
            return None

    tmag = _get_f("TESSMAG")
    teff = _get_f("TEFF")
    rad = _get_f("RADIUS")
    logg = _get_f("LOGG")
    crowdsap = _get_f("CROWDSAP")
    ra = _get_f("RA_OBJ")
    dec = _get_f("DEC_OBJ")

    # Derive mass in solar masses from logg and radius: g/g_sun = M/R^2, logg_sun = 4.4381
    mass = None
    if rad is not None and logg is not None and rad > 0:
        mass = float((10.0 ** (logg - 4.4381)) * (rad**2))

    # Convert CROWDSAP (fraction of flux in aperture from target) to contamination ratio
    contratio = None
    if crowdsap is not None and 0 < crowdsap <= 1.0:
        contratio = float((1.0 - crowdsap) / crowdsap)

    return {
        "Tmag": tmag,
        "Teff": teff,
        "rad": rad,
        "mass": mass,
        "logg": logg,
        "crowdsap": crowdsap,
        "contratio": contratio,
        "ra": ra,
        "dec": dec,
    }


def _scan_one_star(
    tic_id: int,
    sector: int,
    fits_url: str,
    min_tmag: float,
    max_tmag: float,
    max_rstar: float,
    max_contratio: float,
    out_plot_dir: Path,
    max_scatter_ppm: float = 8000.0,
    max_teff: float = 7500.0,
) -> dict[str, Any]:
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            lc = download_and_read_fits_lc(fits_url, DATA_DIR)
            stellar_params = _extract_meta_stellar_params(lc)

            tmag = stellar_params.get("Tmag")
            rad = stellar_params.get("rad")
            cont = stellar_params.get("contratio")
            teff = stellar_params.get("Teff")

            # Fast physical pre-filter using FITS header metadata
            if tmag is not None and (tmag < min_tmag or tmag > max_tmag):
                return {"tic_id": tic_id, "status": "SKIPPED_MAG", "candidates": [], "plots": [], "error": None}
            if rad is not None and (rad < 0.12 or rad > max_rstar):
                return {"tic_id": tic_id, "status": "SKIPPED_GIANT", "candidates": [], "plots": [], "error": None}
            if cont is not None and cont > max_contratio:
                return {"tic_id": tic_id, "status": "SKIPPED_CROWDED", "candidates": [], "plots": [], "error": None}
            if teff is not None and teff > max_teff:
                return {"tic_id": tic_id, "status": "SKIPPED_HOT", "candidates": [], "plots": [], "error": None}

            cands, diag = detect_single_transits(
                lc,
                tic_id=tic_id,
                sector=sector,
                stellar_params=stellar_params,
                max_lc_scatter_ppm=max_scatter_ppm,
            )

        saved_plots = []
        for rank, c in enumerate(cands, start=1):
            if c.tier in ("PASS_A", "PASS_B"):
                png = out_plot_dir / f"{c.tier}_TIC{tic_id}_S{sector}_r{rank}.png"
                plot_candidate_report(c, diag, png, title_prefix="NEW CANDIDATE")
                saved_plots.append(str(png))

        return {
            "tic_id": tic_id,
            "status": diag.get("status", "OK"),
            "lc_scatter_ppm": diag.get("lc_scatter_ppm"),
            "candidates": cands,
            "plots": saved_plots,
            "error": None,
        }
    except Exception as e:
        return {"tic_id": tic_id, "status": "ERR", "candidates": [], "plots": [], "error": str(e)}


def cmd_hunt(args: argparse.Namespace) -> None:
    warnings.filterwarnings("ignore")
    t_start = time.time()
    sector = args.sector
    folder_name = f"hunt_s{sector}_{args.tag}" if args.tag else f"hunt_s{sector}"
    out_dir = RESULTS_DIR / folder_name
    plot_dir = out_dir / "plots"
    plot_dir.mkdir(parents=True, exist_ok=True)

    print(f"=== NASA TESS Single-Transit Hunt: Sector {sector} ===")
    print("[1/3] Loading NASA Exoplanet Archive, ExoFOP TOI/CTOI, and TESS EB catalogs...")
    cats = KnownCatalogs(DATA_DIR)
    cats.load_all(force_refresh=args.refresh_catalogs)
    known = cats.known_tic_set()
    print(
        f"      Known exclusions loaded: {len(cats.confirmed)} confirmed, {len(cats.tois)} TOIs, "
        f"{len(cats.ctois)} CTOIs, {len(cats.ebs)} TESS EBs -> {len(known)} unique TICs excluded."
    )

    print(f"[2/3] Fetching SPOC 2-minute light curve list for Sector {sector} from STScI MAST...")
    entries = fetch_sector_lc_entries(sector, DATA_DIR)
    unexplored = [(tid, url) for tid, url in entries if tid not in known]
    if args.skip_cached:
        fits_dir = DATA_DIR / "fits"
        cached_names = {p.name for p in fits_dir.glob(f"*s{sector:04d}*lc.fits")} if fits_dir.exists() else set()
        before_n = len(unexplored)
        unexplored = [(tid, url) for tid, url in unexplored if url.rsplit("/", 1)[-1] not in cached_names]
        print(f"      Skipped {before_n - len(unexplored)} already-cached Sector {sector} stars.")
    print(f"      Sector {sector} total SPOC targets: {len(entries)} | Remaining unknown targets: {len(unexplored)}")

    # Deterministic shuffle with seed so multiple sweeps or reproducible runs work cleanly
    rng = random.Random(args.seed)
    rng.shuffle(unexplored)
    batch = unexplored[args.offset : args.offset + args.limit]

    print(
        f"[3/3] Downloading & scanning {len(batch)} unknown Sector {sector} stars ({args.workers} workers; "
        f"header filter Tmag<={args.max_tmag}, R*<={args.max_rstar}R_sun, contratio<={args.max_contratio})..."
    )

    all_cands: list[TransitCandidate] = []
    stats = {
        "fetched": 0,
        "scanned": 0,
        "skipped_meta": 0,
        "high_var": 0,
        "err": 0,
        "pass_a": 0,
        "pass_b": 0,
        "reject": 0,
    }

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {
            ex.submit(
                _scan_one_star,
                tid,
                sector,
                url,
                args.min_tmag,
                args.max_tmag,
                args.max_rstar,
                args.max_contratio,
                plot_dir,
                args.max_scatter,
                args.max_teff,
            ): tid
            for tid, url in batch
        }
        for fut in as_completed(futs):
            res = fut.result()
            stats["fetched"] += 1
            st = res["status"]
            if st == "ERR":
                stats["err"] += 1
            elif st.startswith("SKIPPED_"):
                stats["skipped_meta"] += 1
            elif st == "HIGH_VARIABILITY":
                stats["high_var"] += 1
            else:
                stats["scanned"] += 1

            for c in res["candidates"]:
                all_cands.append(c)
                if c.tier == "PASS_A":
                    stats["pass_a"] += 1
                    print(
                        f"  *** [PASS_A] TIC {c.tic_id} | t0={c.t0_btjd:.4f} | depth={c.depth_ppm:.0f} ppm | "
                        f"dur={c.duration_hr:.2f} hr | SNR_red={c.snr_red:.1f} | Rp~{c.r_planet_rearth or 0:.1f} Re | "
                        f"Pest~{c.est_period_days or 0:.0f} d | flags={c.flags}"
                    )
                elif c.tier == "PASS_B":
                    stats["pass_b"] += 1
                    print(
                        f"    * [PASS_B] TIC {c.tic_id} | t0={c.t0_btjd:.4f} | depth={c.depth_ppm:.0f} ppm | "
                        f"dur={c.duration_hr:.2f} hr | SNR_red={c.snr_red:.1f} | Rp~{c.r_planet_rearth or 0:.1f} Re | "
                        f"flags={c.flags}"
                    )
                else:
                    stats["reject"] += 1

            if stats["fetched"] % 25 == 0 or stats["fetched"] == len(batch):
                elapsed = time.time() - t_start
                print(
                    f"  Progress: {stats['fetched']}/{len(batch)} ({elapsed:.1f}s) | "
                    f"Scanned={stats['scanned']} SkippedMeta={stats['skipped_meta']} HighVar={stats['high_var']} "
                    f"PASS_A={stats['pass_a']} PASS_B={stats['pass_b']} REJECT={stats['reject']} Err={stats['err']}"
                )

    all_cands.sort(key=lambda c: (0 if c.tier == "PASS_A" else 1 if c.tier == "PASS_B" else 2, -c.score))
    rows = [c.to_dict() for c in all_cands]
    if rows:
        df = pd.DataFrame(rows)
        df.to_csv(out_dir / "candidates.csv", index=False)
    (out_dir / "candidates.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    (out_dir / "run_summary.json").write_text(
        json.dumps(
            {
                "sector": sector,
                "seed": args.seed,
                "offset": args.offset,
                "batch_count": len(batch),
                "elapsed_sec": round(time.time() - t_start, 2),
                "stats": stats,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    print(f"\n=== Hunt Complete ({time.time() - t_start:.1f}s) ===")
    print(
        f"Fetched: {stats['fetched']} | Scanned dwarfs: {stats['scanned']} | "
        f"PASS_A: {stats['pass_a']} | PASS_B: {stats['pass_b']} | REJECT: {stats['reject']}"
    )
    print(f"Results saved to: {out_dir}")


def cmd_deep_vet(args: argparse.Namespace) -> None:
    warnings.filterwarnings("ignore")
    tic = args.tic
    out_dir = RESULTS_DIR / "deep_vet" / f"TIC{tic}"
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"=== Deep Vetting TIC {tic} (Sector {args.sector}, t0={args.t0}, dur={args.duration} hr) ===")
    cats = KnownCatalogs(DATA_DIR)
    cats.load_all()
    cat_info = cats.lookup(tic)
    tic_params = cats.get_tic_params([tic]).get(tic, {})
    print(f"[1/5] Local catalog check: {cat_info}")
    print(f"      TIC v8 stellar params: {tic_params}")

    print("[2/5] Checking live ExoFOP-TESS status...")
    exofop = check_exofop_live(tic)
    print(f"      ExoFOP live: {exofop}")

    print("[3/5] Checking SIMBAD, ESA Gaia DR3 (RV/RUWE/companions), and nearby TIC stars...")
    ra, dec = tic_params.get("ra"), tic_params.get("dec")
    simbad = check_simbad(ra, dec, tic)
    print(f"      SIMBAD: {simbad}")
    gaia_sources = check_gaia_dr3_companions(ra, dec)
    print(f"      Gaia DR3 sources within 21.6\": {len(gaia_sources)}")
    for gs in gaia_sources[:6]:
        if "error" in gs:
            print(f"        Gaia error: {gs['error']}")
        else:
            print(
                f"        Gaia {gs.get('source_id')} | G={gs.get('phot_g_mean_mag')} | plx={gs.get('parallax')} | "
                f"RUWE={gs.get('ruwe')} | RV={gs.get('radial_velocity')}±{gs.get('radial_velocity_error')} | "
                f"RV_amp={gs.get('rv_amplitude_robust')} km/s | NSS={gs.get('non_single_star')}"
            )
    neighbors = find_nearby_tic_stars(ra, dec) if (ra is not None and dec is not None) else []
    bright_neighbors = [n for n in neighbors if n["tic_id"] != tic and n["tmag"] <= (tic_params.get("Tmag", 12) + 4.0)]
    print(f"      Nearby stars found: {len(neighbors)} total, {len(bright_neighbors)} within ΔTmag <= 4:")
    for nb in bright_neighbors[:8]:
        print(f"        TIC {nb['tic_id']} | sep={nb['sep_arcsec']:.1f}\" | Tmag={nb['tmag']:.2f}")

    print("[4/5] Running TPF pixel-level difference image & multi-aperture Earth-shine check...")
    tpf_png = out_dir / f"tpf_diff_TIC{tic}_S{args.sector}.png"
    tpf_res = run_tpf_difference_image(tic, args.sector, args.t0, args.duration, neighbors, tpf_png)
    print(f"      TPF diff result: {tpf_res}")
    ma = tpf_res.get("multi_aperture_check") if isinstance(tpf_res, dict) else None
    if isinstance(ma, dict) and "earthshine_sky_oversub_suspect" in ma:
        verdict = "WARNING: EARTHSHINE_SKY_OVERSUB_SUSPECT" if ma["earthshine_sky_oversub_suspect"] else "PASS (Star-concentrated)"
        print(
            f"      Multi-aperture Earth-shine check: {verdict} | "
            f"sky_explained={ma.get('sky_explained_ratio')} | "
            f"7x7/5x5={ma.get('box_7x7_over_5x5_ratio')} | "
            f"ring_med={ma.get('outer_ring_med_dip_per_px')} e-/s/px (SNR={ma.get('outer_ring_ts_snr')}, pos={ma.get('outer_ring_pos_frac')}) | "
            f"local_sky_corr={ma.get('local_sky_corrected_dip_ppm')} ppm (retain={ma.get('local_sky_retention_ratio')})"
        )

    print("[5/5] Scanning ALL available TESS SPOC sectors for repeating transits...")
    multi = scan_all_sectors_for_repeats(tic, stellar_params=tic_params)
    for sec_res in multi:
        print(f"      Sector {sec_res['sector']}: status={sec_res['status']} | candidates={sec_res['n_candidates']}")
        for c in sec_res["candidates"]:
            print(
                f"        -> [{c['tier']}] t0={c['t0_btjd']:.4f} | depth={c['depth_ppm']:.0f} ppm | "
                f"dur={c['duration_hr']:.2f} hr | SNR_red={c['snr_red']:.1f} | flags={c['flags']}"
            )

    report = {
        "tic_id": tic,
        "sector": args.sector,
        "t0_btjd": args.t0,
        "duration_hr": args.duration,
        "catalogs": cat_info,
        "tic_params": tic_params,
        "exofop_live": exofop,
        "simbad": simbad,
        "gaia_dr3": gaia_sources,
        "bright_neighbors": bright_neighbors[:15],
        "tpf_diff": tpf_res,
        "multi_sector": multi,
    }
    report_path = out_dir / "deep_vet_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nDeep vet report saved to: {report_path}")


def cmd_periods(args: argparse.Namespace) -> None:
    from .periods import load_sectors, scan

    try:
        sectors = load_sectors(args.fits_dir, args.tic)
        rows = scan(sectors, args.events, args.duration, args.min_period, args.max_period, args.opposite)
    except (ValueError, OSError, KeyError) as exc:
        raise SystemExit(f"Cannot check periods: {exc}") from exc
    report = dict(
        tic_id=args.tic, events_btjd=sorted(args.events), duration_hr=args.duration,
        opposite=args.opposite, min_period=args.min_period, max_period=args.max_period,
        sectors=[s.number for s in sectors], trials=rows,
    )
    path = RESULTS_DIR / "periods" / f"TIC{args.tic}" / ("opposite.json" if args.opposite else "same.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
    print(f"TIC {args.tic} | cached sectors {report['sectors']} | {len(rows)} trial periods")
    for row in rows:
        depth = row["largest_depth_ppm"]
        text = f"largest fitted depth {depth:.0f} ppm" if depth is not None else "no additional test"
        print(f"{row['period_days']:12.6f} d | measured {row['measured']} | "
              f"insufficient {row['insufficient']} | {text}")
    print(f"Coverage only. No periods confirmed or excluded. Details: {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="NASA TESS Exoplanet Research Pipeline")
    sub = parser.add_subparsers(dest="command", required=True)

    p_cal = sub.add_parser("calibrate", help="Calibrate detector on known single-transit TESS exoplanets")
    p_cal.set_defaults(func=cmd_calibrate)

    p_hunt = sub.add_parser("hunt", help="Scan fresh NASA TESS SPOC 2-min light curves for undiscovered single transits")
    p_hunt.add_argument("--sector", type=int, default=109, help="TESS sector number (default: 109)")
    p_hunt.add_argument("--limit", type=int, default=120, help="Number of prime dwarf stars to scan (default: 120)")
    p_hunt.add_argument("--offset", type=int, default=0, help="Offset in shuffled target pool for sequential sweeps")
    p_hunt.add_argument("--seed", type=int, default=42, help="Random seed for reproducible target sampling")
    p_hunt.add_argument("--min-tmag", type=float, default=4.5, help="Minimum TESS magnitude to skip saturated stars (default: 4.5)")
    p_hunt.add_argument("--max-tmag", type=float, default=11.5, help="Maximum TESS magnitude (default: 11.5)")
    p_hunt.add_argument("--max-rstar", type=float, default=1.6, help="Maximum stellar radius in R_sun (default: 1.6)")
    p_hunt.add_argument("--max-teff", type=float, default=7500.0, help="Maximum stellar Teff in K (default: 7500)")
    p_hunt.add_argument("--max-contratio", type=float, default=0.15, help="Maximum TIC contamination ratio (default: 0.15)")
    p_hunt.add_argument("--max-scatter", type=float, default=8000.0, help="Maximum 2-min LC scatter in ppm (default: 8000)")
    p_hunt.add_argument("--workers", type=int, default=6, help="Concurrent download/scan workers (default: 6)")
    p_hunt.add_argument("--tag", type=str, default="", help="Optional output folder tag (e.g. b2)")
    p_hunt.add_argument("--skip-cached", action="store_true", help="Skip targets whose FITS file is already in data/fits/")
    p_hunt.add_argument("--refresh-catalogs", action="store_true", help="Force re-download of NASA/ExoFOP catalogs")
    p_hunt.set_defaults(func=cmd_hunt)

    p_vet = sub.add_parser("deep-vet", help="Run pixel-level TPF difference imaging, SIMBAD, and multi-sector repeat search")
    p_vet.add_argument("tic", type=int, help="TIC ID to vet")
    p_vet.add_argument("--sector", type=int, required=True, help="Sector where candidate was detected")
    p_vet.add_argument("--t0", type=float, required=True, help="Mid-transit time in BTJD")
    p_vet.add_argument("--duration", type=float, required=True, help="Transit duration in hours")
    p_vet.set_defaults(func=cmd_deep_vet)

    p_periods = sub.add_parser("periods", help="Test repeat times against local SPOC light curves")
    p_periods.add_argument("tic", type=int)
    p_periods.add_argument("--events", type=float, nargs="+", required=True, help="Known midpoints in BTJD")
    p_periods.add_argument("--duration", type=float, required=True, help="Template duration in hours")
    p_periods.add_argument("--min-period", type=float, required=True, help="Minimum orbital period in days")
    p_periods.add_argument("--max-period", type=float, help="Maximum orbital period in days")
    p_periods.add_argument("--opposite", action="store_true", help="Two opposite eclipses half a cycle apart")
    p_periods.add_argument("--fits-dir", type=Path, default=DATA_DIR / "fits", help="Local SPOC LC directory")
    p_periods.set_defaults(func=cmd_periods)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
