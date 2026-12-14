"""Deep vetting tools: multi-sector repeat search, TPF difference imaging, SIMBAD & neighbor check."""

from __future__ import annotations

import warnings
from pathlib import Path
from typing import Any

import lightkurve as lk
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import requests
from astroquery.mast import Catalogs
from astroquery.simbad import Simbad

from .detector import detect_single_transits


def check_simbad(ra: float | None, dec: float | None, tic_id: int) -> dict[str, Any]:
    """Query SIMBAD via Harvard CfA TAP mirror (reliable fallback when CDS Strasbourg is unreachable)."""
    info: dict[str, Any] = {"matched": False, "entries": []}
    if ra is None or dec is None:
        return info
    try:
        q = (
            "SELECT main_id, otype, sp_type, ra, dec FROM basic "
            f"WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, 0.008)) = 1"
        )
        r = requests.get(
            "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync",
            params={"request": "doQuery", "lang": "adql", "format": "csv", "query": q},
            timeout=25,
        )
        if r.status_code == 200:
            lines = [ln for ln in r.text.strip().splitlines() if ln.strip()]
            if len(lines) > 1:
                import csv
                import io

                reader = csv.DictReader(io.StringIO(r.text))
                entries = list(reader)
                info["matched"] = len(entries) > 0
                info["entries"] = entries
    except Exception as e:
        info["error"] = str(e)
    return info


def check_gaia_dr3_companions(ra: float | None, dec: float | None, radius_deg: float = 0.006) -> list[dict[str, Any]]:
    """Query ESA Gaia DR3 TAP (with automatic VizieR CfA fallback when ESA Archive is busy)."""
    if ra is None or dec is None:
        return []
    import csv
    import io

    adql = f"""
    SELECT source_id, ra, dec, phot_g_mean_mag, parallax, parallax_error, pmra, pmdec,
           ruwe, radial_velocity, radial_velocity_error, rv_amplitude_robust, rv_nb_transits,
           non_single_star, phot_variable_flag, teff_gspphot
    FROM gaiadr3.gaia_source
    WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {radius_deg}))
    """
    try:
        r = requests.get(
            "https://gea.esac.esa.int/tap-server/tap/sync",
            params={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
            timeout=15,
        )
        if r.status_code == 200 and r.text.lstrip().startswith("source_id,"):
            return list(csv.DictReader(io.StringIO(r.text)))
    except Exception:
        pass

    # Fallback: VizieR Harvard CfA mirror (I/355/gaiadr3)
    try:
        rad_arcsec = radius_deg * 3600.0
        r = requests.get(
            "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv",
            params={
                "-source": "I/355/gaiadr3",
                "-c": f"{ra} {dec}",
                "-c.rs": f"{rad_arcsec:.1f}",
                "-out": "Source,RA_ICRS,DE_ICRS,Gmag,RPmag,Plx,e_Plx,pmRA,pmDE,RUWE,RV,e_RV,NSS",
                "-out.max": "20",
            },
            timeout=20,
        )
        if r.status_code == 200:
            lines = [ln for ln in r.text.splitlines() if ln.strip() and not ln.startswith("#")]
            if len(lines) >= 4:
                header = [h.strip() for h in lines[0].split("\t")]
                out = []
                for ln in lines[3:]:
                    vals = [v.strip() for v in ln.split("\t")]
                    if len(vals) < len(header):
                        continue
                    row = dict(zip(header, vals))
                    out.append(
                        {
                            "source_id": row.get("Source"),
                            "ra": row.get("RA_ICRS"),
                            "dec": row.get("DE_ICRS"),
                            "phot_g_mean_mag": row.get("Gmag"),
                            "parallax": row.get("Plx"),
                            "ruwe": row.get("RUWE"),
                            "radial_velocity": row.get("RV"),
                            "radial_velocity_error": row.get("e_RV"),
                            "rv_amplitude_robust": None,
                            "non_single_star": row.get("NSS"),
                            "source_mirror": "vizier_cfa",
                        }
                    )
                return out
    except Exception as e:
        return [{"error": str(e)}]
    return []


def check_exofop_live(tic_id: int) -> dict[str, Any]:
    """Check ExoFOP-TESS public JSON summary for a TIC ID."""
    url = f"https://exofop.ipac.caltech.edu/tess/target.php?id={tic_id}&json"
    try:
        r = requests.get(url, timeout=20)
        if r.status_code == 200:
            data = r.json()
            return {
                "status": "OK",
                "tois": data.get("tois", []),
                "ctois": data.get("ctois", []),
                "notes_count": len(data.get("notes", [])),
                "spec_count": len(data.get("spectroscopy", [])),
                "imaging_count": len(data.get("imaging", [])),
                "tfop_sg": data.get("basic_info", {}).get("tfop_master_priority"),
            }
    except Exception as e:
        return {"status": "ERR", "error": str(e)}
    return {"status": "HTTP_ERR"}


def find_nearby_tic_stars(ra: float, dec: float, radius_arcsec: float = 84.0) -> list[dict[str, Any]]:
    """Query MAST TIC around target to detect contaminating bright neighbors within ~4 TESS pixels."""
    neighbors: list[dict[str, Any]] = []
    try:
        from astropy.coordinates import SkyCoord
        import astropy.units as u

        coord = SkyCoord(ra=ra * u.deg, dec=dec * u.deg)
        tbl = Catalogs.query_region(coord, radius=radius_arcsec * u.arcsec, catalog="Tic")
        if tbl is not None and len(tbl) > 0:
            for row in tbl:
                tmag = row["Tmag"]
                if tmag is None or (hasattr(tmag, "mask") and tmag.mask) or float(tmag) > 17.5:
                    continue
                neighbors.append(
                    {
                        "tic_id": int(row["ID"]),
                        "tmag": float(tmag),
                        "ra": float(row["ra"]),
                        "dec": float(row["dec"]),
                        "sep_arcsec": float(row["dstArcSec"]),
                    }
                )
            neighbors.sort(key=lambda x: x["sep_arcsec"])
    except Exception as e:
        print(f"[warn] Nearby TIC query failed: {e}")
    return neighbors


def run_tpf_difference_image(
    tic_id: int,
    sector: int,
    t0_btjd: float,
    duration_hr: float,
    neighbors: list[dict[str, Any]],
    out_path: Path,
) -> dict[str, Any]:
    """Download SPOC Target Pixel File and build an in-transit minus out-of-transit difference image."""
    result: dict[str, Any] = {"status": "SKIPPED"}
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            sr = lk.search_targetpixelfile(f"TIC {tic_id}", author="SPOC", sector=sector)
            if len(sr) == 0:
                return {"status": "NO_TPF"}
            tpf = sr[0].download()
            if tpf is None:
                return {"status": "DOWNLOAD_FAILED"}

        t = tpf.time.value
        flux3d = tpf.flux.value  # shape (N, ny, nx)
        dur_d = duration_hr / 24.0

        in_mask = np.abs(t - t0_btjd) <= 0.45 * dur_d
        oot_mask = (np.abs(t - t0_btjd) >= 0.8 * dur_d) & (np.abs(t - t0_btjd) <= max(0.8, 2.5 * dur_d))

        if np.sum(in_mask) < 5 or np.sum(oot_mask) < 15:
            return {"status": "INSUFFICIENT_CADENCES"}

        oot_img = np.nanmedian(flux3d[oot_mask], axis=0)
        in_img = np.nanmedian(flux3d[in_mask], axis=0)
        diff_img = oot_img - in_img  # Positive = pixel dimmed during transit!

        # Compute pixel coordinates of brightest dimming peak vs aperture & target star
        peak_y, peak_x = np.unravel_index(np.nanargmax(diff_img), diff_img.shape)
        ap_mask = tpf.pipeline_mask

        # World-to-pixel conversion for target & neighbors
        wcs = tpf.wcs
        target_px = None
        neighbor_px = []
        if wcs is not None and neighbors:
            from astropy.coordinates import SkyCoord
            import astropy.units as u

            for nb in neighbors[:15]:
                sc = SkyCoord(ra=nb["ra"] * u.deg, dec=nb["dec"] * u.deg)
                px, py = wcs.world_to_pixel(sc)
                entry = {**nb, "px": float(px), "py": float(py)}
                if nb["tic_id"] == tic_id:
                    target_px = entry
                else:
                    neighbor_px.append(entry)

        # Plot 3-panel TPF diagnostic: OOT mean image, Difference image (OOT - IN), and SNR difference
        fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), dpi=140, facecolor="white")
        ny, nx = oot_img.shape
        extent = [-0.5, nx - 0.5, -0.5, ny - 0.5]

        # 1. Out-of-transit log image + aperture + neighbors
        ax = axes[0]
        im0 = ax.imshow(np.log10(np.maximum(oot_img, 1.0)), origin="lower", cmap="viridis", extent=extent)
        if ap_mask is not None:
            for r_i in range(ny):
                for c_i in range(nx):
                    if ap_mask[r_i, c_i]:
                        ax.add_patch(plt.Rectangle((c_i - 0.5, r_i - 0.5), 1, 1, fill=False, edgecolor="#facc15", lw=1.4))
        if target_px:
            ax.plot(target_px["px"], target_px["py"], "*", color="red", markersize=11, label=f"Target TIC {tic_id}")
        for nb in neighbor_px:
            if -0.5 <= nb["px"] <= nx - 0.5 and -0.5 <= nb["py"] <= ny - 0.5:
                sz = max(3.5, 11.0 - 0.45 * nb["tmag"])
                ax.plot(nb["px"], nb["py"], "o", color="white", markeredgecolor="black", markersize=sz)
        ax.set_title("Out-of-Transit (log10 flux) + Aperture", fontsize=10, fontweight="bold")
        ax.set_xlabel("Pixel X")
        ax.set_ylabel("Pixel Y")
        plt.colorbar(im0, ax=ax, fraction=0.046)

        # 2. Difference image (OOT - IN): bright yellow/red = where the dip happened!
        ax = axes[1]
        vmax = float(np.nanpercentile(np.abs(diff_img), 99))
        im1 = ax.imshow(diff_img, origin="lower", cmap="RdBu_r", vmin=-vmax, vmax=vmax, extent=extent)
        if ap_mask is not None:
            for r_i in range(ny):
                for c_i in range(nx):
                    if ap_mask[r_i, c_i]:
                        ax.add_patch(plt.Rectangle((c_i - 0.5, r_i - 0.5), 1, 1, fill=False, edgecolor="black", lw=1.2, ls="--"))
        if target_px:
            ax.plot(target_px["px"], target_px["py"], "*", color="lime", markeredgecolor="black", markersize=12, label="Target")
        ax.plot(peak_x, peak_y, "x", color="black", markersize=10, markeredgewidth=2.2, label="Max Dip Pixel")
        for nb in neighbor_px:
            if -0.5 <= nb["px"] <= nx - 0.5 and -0.5 <= nb["py"] <= ny - 0.5:
                ax.plot(nb["px"], nb["py"], "o", color="none", markeredgecolor="cyan", markersize=7, lw=1.2)
        ax.set_title("Difference Image (OOT - In-Transit)\nRed = Dimmed Pixel", fontsize=10, fontweight="bold")
        ax.set_xlabel("Pixel X")
        ax.legend(loc="upper right", fontsize=8)
        plt.colorbar(im1, ax=ax, fraction=0.046)

        # 3. Per-pixel SNR of the dip
        ax = axes[2]
        oot_std = np.nanstd(flux3d[oot_mask], axis=0) / np.sqrt(max(1, np.sum(in_mask)))
        snr_img = np.where(oot_std > 0, diff_img / oot_std, 0.0)
        im2 = ax.imshow(snr_img, origin="lower", cmap="inferno", vmin=0, vmax=max(5.0, float(np.nanmax(snr_img))), extent=extent)
        if target_px:
            ax.plot(target_px["px"], target_px["py"], "*", color="cyan", markeredgecolor="black", markersize=12)
        ax.set_title("Per-Pixel Dimming SNR", fontsize=10, fontweight="bold")
        ax.set_xlabel("Pixel X")
        plt.colorbar(im2, ax=ax, fraction=0.046)

        fig.suptitle(f"TPF Pixel-Level Difference Vetting — TIC {tic_id} (Sector {sector}, t0={t0_btjd:.4f})", fontsize=12.5, fontweight="bold")
        fig.tight_layout()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=140)
        plt.close(fig)

        dist_px = None
        if target_px is not None:
            dist_px = float(np.hypot(peak_x - target_px["px"], peak_y - target_px["py"]))

        # Automated Leave-One-Pixel-Out (LOPO) test to catch single-pixel Background Eclipsing Binaries!
        lopo_info: dict[str, Any] = {}
        if ap_mask is not None and np.sum(ap_mask) >= 3:
            def _lin_dip(arr1d: np.ndarray) -> tuple[float, float]:
                vo = oot_mask & np.isfinite(arr1d)
                vi = in_mask & np.isfinite(arr1d)
                if np.sum(vo) < 15 or np.sum(vi) < 5:
                    return 0.0, 0.0
                sl, ic = np.polyfit(t[vo] - t0_btjd, arr1d[vo], 1)
                dip_e = float(np.median((sl * (t[vi] - t0_btjd) + ic) - arr1d[vi]))
                dip_ppm = dip_e / max(abs(ic), 1.0) * 1e6
                return dip_e, dip_ppm

            full_e, full_ppm = _lin_dip(np.nansum(flux3d[:, ap_mask], axis=1))
            ap_coords = np.argwhere(ap_mask)
            best_pix_e = -1e18
            best_pix_rc = (int(peak_y), int(peak_x))
            for r_i, c_i in ap_coords:
                pe, _ = _lin_dip(flux3d[:, r_i, c_i])
                if pe > best_pix_e:
                    best_pix_e = pe
                    best_pix_rc = (int(r_i), int(c_i))

            ap_lopo = ap_mask.copy()
            ap_lopo[best_pix_rc[0], best_pix_rc[1]] = False
            lopo_e, lopo_ppm = _lin_dip(np.nansum(flux3d[:, ap_lopo], axis=1))
            retention = float(lopo_e / full_e) if full_e > 1e-3 else None
            max_pix_frac = float(best_pix_e / full_e) if full_e > 1e-3 else None
            beb_suspect = bool(
                (retention is not None and retention < 0.25)
                or (max_pix_frac is not None and max_pix_frac > 0.78)
            )
            lopo_sky = None
            if wcs is not None:
                sc_p = wcs.pixel_to_world(best_pix_rc[1], best_pix_rc[0])
                lopo_sky = [round(float(sc_p.ra.deg), 6), round(float(sc_p.dec.deg), 6)]
            lopo_info = {
                "full_ap_dip_ppm": round(float(full_ppm), 1),
                "full_ap_dip_e": round(float(full_e), 2),
                "dominant_pixel_xy": [best_pix_rc[1], best_pix_rc[0]],
                "dominant_pixel_sky_radec": lopo_sky,
                "dominant_pixel_dip_e": round(float(best_pix_e), 2),
                "lopo_dip_ppm": round(float(lopo_ppm), 1),
                "lopo_retention_ratio": round(retention, 3) if retention is not None else None,
                "dominant_pixel_fraction": round(max_pix_frac, 3) if max_pix_frac is not None else None,
                "single_pixel_beb_suspect": beb_suspect,
            }

        result = {
            "status": "OK",
            "peak_pixel": [int(peak_x), int(peak_y)],
            "peak_in_aperture": bool(ap_mask[peak_y, peak_x]) if ap_mask is not None else None,
            "peak_dist_from_target_px": dist_px,
            "max_pixel_snr": float(np.nanmax(snr_img)),
            "lopo_check": lopo_info,
            "plot_path": str(out_path),
        }
    except Exception as e:
        result = {"status": "ERR", "error": str(e)}
    return result


def scan_all_sectors_for_repeats(
    tic_id: int,
    stellar_params: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Search ALL available TESS SPOC sectors for a TIC to see if the transit repeats."""
    findings: list[dict[str, Any]] = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sr = lk.search_lightcurve(f"TIC {tic_id}", author="SPOC")
        if len(sr) == 0:
            return findings

        # Keep 120s cadence if multiple cadences exist for the same sector
        seen_sectors: set[int] = set()
        for row_idx in range(len(sr)):
            row = sr[row_idx]
            mission_str = str(row.mission[0]) if hasattr(row.mission, "__len__") else str(row.mission)
            sec = int(mission_str.split()[-1]) if mission_str.split()[-1].isdigit() else -1
            exptime = float(row.exptime[0].value) if hasattr(row.exptime[0], "value") else float(row.exptime[0])
            if sec in seen_sectors or exptime < 100:  # Prefer standard 120s SPOC light curves
                continue
            seen_sectors.add(sec)
            try:
                lc = row.download()
                cands, diag = detect_single_transits(lc, tic_id=tic_id, sector=sec, stellar_params=stellar_params)
                findings.append(
                    {
                        "sector": sec,
                        "status": diag.get("status"),
                        "n_candidates": len(cands),
                        "candidates": [c.to_dict() for c in cands],
                    }
                )
            except Exception as e:
                findings.append({"sector": sec, "status": f"ERR: {e}", "n_candidates": 0, "candidates": []})
    return findings
