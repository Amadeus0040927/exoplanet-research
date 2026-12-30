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
    """Check ExoFOP-TESS public JSON summary AND HTML observing notes page for a TIC ID."""
    import re

    url = f"https://exofop.ipac.caltech.edu/tess/target.php?id={tic_id}&json"
    notes_url = f"https://exofop.ipac.caltech.edu/tess/edit_obsnotes.php?id={tic_id}"
    try:
        r = requests.get(url, timeout=20)
        if r.status_code == 200:
            data = r.json()
            obsnotes_html_count: int | None = None
            try:
                rn = requests.get(notes_url, timeout=20)
                if rn.status_code == 200:
                    obsnotes_html_count = len(re.findall(r"data tag\s+\d+", rn.text))
            except Exception:
                obsnotes_html_count = None
            json_notes = len(data.get("notes") or [])
            total_notes = max(json_notes, obsnotes_html_count or 0)
            return {
                "status": "OK",
                "tois": data.get("tois") or [],
                "ctois": data.get("ctois") or [],
                "notes_count": total_notes,
                "obsnotes_html_count": obsnotes_html_count,
                "time_series_count": len(data.get("time_series") or []),
                "spec_count": len(data.get("spectroscopy") or []),
                "imaging_count": len(data.get("imaging") or []),
                "files_count": len(data.get("files") or []),
                "tfop_sg": (data.get("basic_info") or {}).get("tfop_master_priority"),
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
            # Prefer standard 120s cadence TPF over huge 20s fast-cadence TPF when both exist
            tpf_idx = 0
            for i in range(len(sr)):
                exp_raw = sr[i].exptime[0]
                exp = float(exp_raw.value) if hasattr(exp_raw, "value") else float(exp_raw)
                if 100.0 <= exp <= 150.0:
                    tpf_idx = i
                    break
            tpf = sr[tpf_idx].download()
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
        ny, nx = oot_img.shape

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

        def _lin_dip_stats(arr1d: np.ndarray) -> tuple[float, float, float]:
            """Linearly detrend OOT window and return (dip_e, dip_ppm, snr)."""
            vo = oot_mask & np.isfinite(arr1d)
            vi = in_mask & np.isfinite(arr1d)
            if int(np.sum(vo)) < 15 or int(np.sum(vi)) < 5:
                return 0.0, 0.0, 0.0
            sl, ic = np.polyfit(t[vo] - t0_btjd, arr1d[vo], 1)
            base_in = sl * (t[vi] - t0_btjd) + ic
            base_oot = sl * (t[vo] - t0_btjd) + ic
            dip_e = float(np.median(base_in - arr1d[vi]))
            dip_ppm = dip_e / max(abs(float(ic)), 1.0) * 1e6
            res_oot = arr1d[vo] - base_oot
            oot_mad = 1.4826 * float(np.median(np.abs(res_oot - np.median(res_oot))))
            snr = dip_e / max(oot_mad / np.sqrt(max(1, int(np.sum(vi)))), 1e-9)
            return dip_e, dip_ppm, snr

        # Automated Leave-One-Pixel-Out (LOPO) test to catch single-pixel Background Eclipsing Binaries!
        lopo_info: dict[str, Any] = {}
        full_ap_dip_e = 0.0
        full_ap_dip_ppm = 0.0
        if ap_mask is not None and int(np.sum(ap_mask)) >= 3:
            full_e, full_ppm, _ = _lin_dip_stats(np.nansum(flux3d[:, ap_mask], axis=1))
            full_ap_dip_e, full_ap_dip_ppm = full_e, full_ppm
            ap_coords = np.argwhere(ap_mask)
            best_pix_e = -1e18
            best_pix_rc = (int(peak_y), int(peak_x))
            for r_i, c_i in ap_coords:
                pe, _, _ = _lin_dip_stats(flux3d[:, r_i, c_i])
                if pe > best_pix_e:
                    best_pix_e = pe
                    best_pix_rc = (int(r_i), int(c_i))

            ap_lopo = ap_mask.copy()
            ap_lopo[best_pix_rc[0], best_pix_rc[1]] = False
            lopo_e, lopo_ppm, _ = _lin_dip_stats(np.nansum(flux3d[:, ap_lopo], axis=1))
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

        # Multi-aperture concentric box test + outer-ring sky over-subtraction (Earth-shine) check!
        # Real transits/eclipses plateau in e-/s once the stellar PSF is enclosed (3x3 -> 5x5 -> 7x7)
        # and show ~0 median dimming in the outer 7x7\5x5 sky annulus, whereas Earth-shine / scattered-light
        # background over-subtraction drops every sky pixel uniformly so the dip grows linearly with area.
        multi_ap_info: dict[str, Any] = {}
        try:
            if ap_mask is not None and int(np.sum(ap_mask)) > 0:
                star_search_img = np.where(ap_mask & np.isfinite(oot_img), oot_img, -np.inf)
            else:
                star_search_img = np.where(np.isfinite(oot_img), oot_img, -np.inf)
            cy, cx = np.unravel_index(int(np.argmax(star_search_img)), oot_img.shape)

            # Optimal 2x2 core containing (cy, cx) with maximal OOT stellar flux
            best_2x2_mask = None
            best_2x2_flux = -np.inf
            for y0 in (cy - 1, cy):
                for x0 in (cx - 1, cx):
                    if 0 <= y0 and y0 + 2 <= ny and 0 <= x0 and x0 + 2 <= nx:
                        cand_m = np.zeros((ny, nx), dtype=bool)
                        cand_m[y0 : y0 + 2, x0 : x0 + 2] = True
                        fsum = float(np.nansum(oot_img[cand_m]))
                        if fsum > best_2x2_flux:
                            best_2x2_flux = fsum
                            best_2x2_mask = cand_m

            def _box_mask(size: int) -> np.ndarray:
                h = size // 2
                m = np.zeros((ny, nx), dtype=bool)
                m[max(0, cy - h) : min(ny, cy + h + 1), max(0, cx - h) : min(nx, cx + h + 1)] = True
                return m

            m3 = _box_mask(3)
            m5 = _box_mask(5)
            m7 = _box_mask(7)
            ap_ref = ap_mask if (ap_mask is not None and int(np.sum(ap_mask)) > 0) else m3
            ap_npix = int(np.sum(ap_ref))

            if ap_mask is None or int(np.sum(ap_mask)) < 3:
                full_ap_dip_e, full_ap_dip_ppm, _ = _lin_dip_stats(np.nansum(flux3d[:, ap_ref], axis=1))

            box_specs = [
                ("2x2", best_2x2_mask),
                ("3x3", m3),
                ("5x5", m5),
                ("7x7", m7),
                ("spoc_ap", ap_ref),
            ]
            boxes_out: dict[str, dict[str, Any]] = {}
            for bname, bmask in box_specs:
                if bmask is None or int(np.sum(bmask)) == 0:
                    continue
                npix = int(np.sum(bmask))
                de, dppm, bsnr = _lin_dip_stats(np.nansum(flux3d[:, bmask], axis=1))
                boxes_out[bname] = {
                    "n_pix": npix,
                    "dip_e": round(float(de), 2),
                    "dip_ppm": round(float(dppm), 1),
                    "dip_per_px": round(float(de / npix), 4),
                    "snr": round(float(bsnr), 2),
                }

            # Outer sky annulus (7x7 \ 5x5 excluding SPOC aperture; robust median rejects point sources)
            ring_mask = m7 & (~m5) & (~ap_ref)
            if int(np.sum(ring_mask)) < 8:
                ring_mask = m7 & (~m5)
            if int(np.sum(ring_mask)) < 5:
                ring_mask = (~ap_ref) & (~m3)
            if int(np.sum(ring_mask)) < 3:
                ring_mask = ~ap_ref

            ring_npix = int(np.sum(ring_mask))
            ring_med_per_px = 0.0
            ring_pos_frac = 0.0
            ring_ts_dip_per_px = 0.0
            ring_ts_snr = 0.0
            local_sky_corr_e = full_ap_dip_e
            local_sky_corr_ppm = full_ap_dip_ppm
            local_sky_retention: float | None = None
            sky_explained_ratio: float | None = None

            if ring_npix >= 3:
                ring_coords = np.argwhere(ring_mask)
                ring_pix_dips = [_lin_dip_stats(flux3d[:, r_i, c_i])[0] for r_i, c_i in ring_coords]
                ring_arr = np.asarray(ring_pix_dips, dtype=np.float64)
                ring_med_per_px = float(np.median(ring_arr))
                ring_pos_frac = float(np.mean(ring_arr > 0.0))

                ring_ts = np.nanmedian(flux3d[:, ring_mask], axis=1)
                ring_ts_dip_per_px, _, ring_ts_snr = _lin_dip_stats(ring_ts)

                ap_ts = np.nansum(flux3d[:, ap_ref], axis=1)
                local_sky_corr_e, local_sky_corr_ppm, _ = _lin_dip_stats(ap_ts - ring_ts * float(ap_npix))
                if full_ap_dip_e > 1e-3:
                    sky_explained_ratio = float((ring_med_per_px * float(ap_npix)) / full_ap_dip_e)
                    local_sky_retention = float(local_sky_corr_e / full_ap_dip_e)

            d3_e = boxes_out.get("3x3", {}).get("dip_e", 0.0)
            d5_e = boxes_out.get("5x5", {}).get("dip_e", 0.0)
            d7_e = boxes_out.get("7x7", {}).get("dip_e", 0.0)
            d7_ppm = boxes_out.get("7x7", {}).get("dip_ppm", 0.0)

            ratio_7_over_5 = float(d7_e / d5_e) if d5_e > 1e-3 else None
            ratio_7_over_spoc_ppm = float(d7_ppm / full_ap_dip_ppm) if full_ap_dip_ppm > 1.0 else None
            core_3_over_7 = float(d3_e / d7_e) if d7_e > 1e-3 else None

            # Optional unsubtracted (FLUX + FLUX_BKG) diagnostic in SPOC aperture
            spoc_bkg_rise_e: float | None = None
            spoc_unsub_dip_e: float | None = None
            bkg3d_obj = getattr(tpf, "flux_bkg", None)
            if bkg3d_obj is not None:
                bkg3d = bkg3d_obj.value if hasattr(bkg3d_obj, "value") else np.asarray(bkg3d_obj)
                if bkg3d.shape == flux3d.shape:
                    bkg_ap_ts = np.nansum(bkg3d[:, ap_ref], axis=1)
                    ap_ts_raw = np.nansum(flux3d[:, ap_ref], axis=1)
                    bd_e, _, _ = _lin_dip_stats(bkg_ap_ts)
                    td_e, _, _ = _lin_dip_stats(ap_ts_raw + bkg_ap_ts)
                    spoc_bkg_rise_e = round(float(-bd_e), 2)
                    spoc_unsub_dip_e = round(float(td_e), 2)

            # Flag spatially extended Earth-shine / sky-background over-subtraction
            earthshine_suspect = False
            if full_ap_dip_e > 1e-3 and sky_explained_ratio is not None:
                if ring_pos_frac >= 0.70 and ring_ts_snr >= 3.0 and (
                    sky_explained_ratio >= 0.45
                    or (
                        sky_explained_ratio >= 0.25
                        and (
                            (ratio_7_over_5 is not None and ratio_7_over_5 >= 1.25)
                            or (ratio_7_over_spoc_ppm is not None and ratio_7_over_spoc_ppm >= 1.25)
                        )
                    )
                ):
                    earthshine_suspect = True
                elif (
                    ring_ts_snr >= 2.5
                    and sky_explained_ratio >= 0.20
                    and ratio_7_over_5 is not None
                    and ratio_7_over_5 >= 1.35
                    and ratio_7_over_spoc_ppm is not None
                    and ratio_7_over_spoc_ppm >= 1.35
                    and core_3_over_7 is not None
                    and core_3_over_7 < 0.40
                ):
                    earthshine_suspect = True

            multi_ap_info = {
                "star_center_xy": [int(cx), int(cy)],
                "boxes": boxes_out,
                "outer_ring_npix": ring_npix,
                "outer_ring_med_dip_per_px": round(float(ring_med_per_px), 4),
                "outer_ring_ts_dip_per_px": round(float(ring_ts_dip_per_px), 4),
                "outer_ring_ts_snr": round(float(ring_ts_snr), 2),
                "outer_ring_pos_frac": round(float(ring_pos_frac), 3),
                "sky_explained_ratio": round(float(sky_explained_ratio), 3) if sky_explained_ratio is not None else None,
                "local_sky_corrected_dip_e": round(float(local_sky_corr_e), 2),
                "local_sky_corrected_dip_ppm": round(float(local_sky_corr_ppm), 1),
                "local_sky_retention_ratio": round(float(local_sky_retention), 3) if local_sky_retention is not None else None,
                "box_7x7_over_5x5_ratio": round(float(ratio_7_over_5), 3) if ratio_7_over_5 is not None else None,
                "box_7x7_over_spoc_ppm_ratio": round(float(ratio_7_over_spoc_ppm), 3) if ratio_7_over_spoc_ppm is not None else None,
                "core_3x3_over_7x7_ratio": round(float(core_3_over_7), 3) if core_3_over_7 is not None else None,
                "spoc_bkg_rise_e": spoc_bkg_rise_e,
                "spoc_unsubtracted_tot_dip_e": spoc_unsub_dip_e,
                "earthshine_sky_oversub_suspect": earthshine_suspect,
            }
        except Exception as e_ma:
            multi_ap_info = {"error": str(e_ma)}

        # Plot 4-panel TPF diagnostic: OOT mean image, Difference image (OOT - IN), SNR, and Multi-Aperture Scaling
        fig, axes = plt.subplots(1, 4, figsize=(19.5, 4.9), dpi=140, facecolor="white")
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
        ax.set_title("1. Out-of-Transit (log10 flux) + Aperture", fontsize=9.8, fontweight="bold")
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
        ax.set_title("2. Difference Image (OOT - In-Transit)\nRed = Dimmed Pixel", fontsize=9.8, fontweight="bold")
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
        ax.set_title("3. Per-Pixel Dimming SNR", fontsize=9.8, fontweight="bold")
        ax.set_xlabel("Pixel X")
        plt.colorbar(im2, ax=ax, fraction=0.046)

        # 4. Multi-aperture scaling & Earth-shine sky-background check
        ax = axes[3]
        if "boxes" in multi_ap_info and multi_ap_info["boxes"]:
            labels_bar = []
            vals_e = []
            vals_ppm = []
            colors_bar = []
            for key, lbl, col in [
                ("2x2", "2x2", "#0284c7"),
                ("3x3", "3x3", "#0ea5e9"),
                ("5x5", "5x5", "#2563eb"),
                ("7x7", "7x7", "#4f46e5"),
                ("spoc_ap", "SPOC", "#0f766e"),
            ]:
                if key in multi_ap_info["boxes"]:
                    labels_bar.append(f"{lbl}\n({multi_ap_info['boxes'][key]['n_pix']}px)")
                    vals_e.append(multi_ap_info["boxes"][key]["dip_e"])
                    vals_ppm.append(multi_ap_info["boxes"][key]["dip_ppm"])
                    colors_bar.append(col)
            labels_bar.append("SPOC\n-SkyRing")
            vals_e.append(multi_ap_info.get("local_sky_corrected_dip_e", 0.0))
            vals_ppm.append(multi_ap_info.get("local_sky_corrected_dip_ppm", 0.0))
            colors_bar.append("#dc2626" if multi_ap_info.get("earthshine_sky_oversub_suspect") else "#16a34a")

            xpos = np.arange(len(labels_bar))
            bars = ax.bar(xpos, vals_e, color=colors_bar, alpha=0.88, edgecolor="#1e293b", linewidth=0.7)
            ax.axhline(0.0, color="#334155", linewidth=0.9)
            ymax = max(max(vals_e), 1.0)
            ymin = min(min(vals_e), 0.0)
            pad = max(0.18 * (ymax - ymin), 1.0)
            bot_pad = pad * 0.95 if ymin < 0 else pad * 0.35
            ax.set_ylim(ymin - bot_pad, ymax + pad * 1.2)
            for bar, ve, vp in zip(bars, vals_e, vals_ppm):
                va = "bottom" if ve >= 0 else "top"
                dy_txt = 0.03 * (ymax - ymin) if ve >= 0 else -0.03 * (ymax - ymin)
                ax.text(
                    bar.get_x() + bar.get_width() / 2.0,
                    ve + dy_txt,
                    f"{ve:+.1f}\n({vp:+.0f}ppm)",
                    ha="center",
                    va=va,
                    fontsize=7.2,
                    color="#0f172a",
                )
            ax.set_xticks(xpos)
            ax.set_xticklabels(labels_bar, fontsize=7.8)
            ax.set_ylabel("Dip Depth (e-/s)")
            ax.grid(axis="y", alpha=0.25)
            sky_exp = multi_ap_info.get("sky_explained_ratio")
            r75 = multi_ap_info.get("box_7x7_over_5x5_ratio")
            status_lbl = (
                "EARTH-SHINE SUSPECT!"
                if multi_ap_info.get("earthshine_sky_oversub_suspect")
                else "PASS (Star-Focused)"
            )
            title_col = "#b91c1c" if multi_ap_info.get("earthshine_sky_oversub_suspect") else "#15803d"
            ax.set_title(
                f"4. Multi-Aperture: {status_lbl}\n"
                f"SkyExpl={sky_exp if sky_exp is not None else 'N/A'} | 7x7/5x5={r75 if r75 is not None else 'N/A'}",
                fontsize=9.2,
                fontweight="bold",
                color=title_col,
            )
        else:
            ax.text(0.5, 0.5, "Multi-aperture check unavailable", ha="center", va="center", transform=ax.transAxes)
            ax.set_title("4. Multi-Aperture Check", fontsize=9.8, fontweight="bold")

        fig.suptitle(f"TPF Pixel-Level Difference Vetting — TIC {tic_id} (Sector {sector}, t0={t0_btjd:.4f})", fontsize=12.5, fontweight="bold")
        fig.tight_layout()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out_path, dpi=140)
        plt.close(fig)

        dist_px = None
        if target_px is not None:
            dist_px = float(np.hypot(peak_x - target_px["px"], peak_y - target_px["py"]))

        result = {
            "status": "OK",
            "peak_pixel": [int(peak_x), int(peak_y)],
            "peak_in_aperture": bool(ap_mask[peak_y, peak_x]) if ap_mask is not None else None,
            "peak_dist_from_target_px": dist_px,
            "max_pixel_snr": float(np.nanmax(snr_img)),
            "lopo_check": lopo_info,
            "multi_aperture_check": multi_ap_info,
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


def scan_tesscut_archival_sectors(
    ra: float,
    dec: float,
    exclude_sectors: set[int] | None = None,
    max_sky_e_per_px: float = 280.0,
    min_depth_ppm: float = 2500.0,
    min_snr: float = 6.5,
) -> list[dict[str, Any]]:
    """Scan FFI-only archival TESS sectors via TESScut 2D-plane photometry including calm Q=2048 cadences.

    Preserves mild QUALITY==2048 (StrayLight) cadences whenever outer-ring sky < max_sky_e_per_px,
    recovering repeat transits missed by strict Q==0 filtering (e.g. TIC 299098988 S30, TIC 262590678 S92).
    """
    from astropy.coordinates import SkyCoord
    from astropy.wcs import WCS
    import astropy.units as u
    from astroquery.mast import Tesscut

    coord = SkyCoord(ra=ra * u.deg, dec=dec * u.deg)
    results: list[dict[str, Any]] = []
    try:
        sec_tbl = Tesscut.get_sectors(coordinates=coord)
    except Exception as e:
        return [{"status": f"ERR: {e}"}]

    for row in sec_tbl:
        sec = int(row["sector"])
        if exclude_sectors and sec in exclude_sectors:
            continue
        try:
            hl = Tesscut.get_cutouts(coordinates=coord, size=7, sector=sec)
            if not hl:
                continue
            d = hl[0][1].data
            t = np.asarray(d["TIME"], dtype=np.float64)
            q = np.asarray(d["QUALITY"], dtype=np.int64)
            f = np.asarray(d["FLUX"], dtype=np.float64)
            w = WCS(hl[0][2].header)
            tx, ty = [float(v) for v in w.world_to_pixel(coord)]
            yy, xx = np.mgrid[0:7, 0:7]
            sk = np.hypot(xx - tx, yy - ty) >= 2.5
            c3 = (np.abs(xx - round(tx)) <= 1) & (np.abs(yy - round(ty)) <= 1)
            sky = np.nanmedian(f[:, sk], axis=1)
            g = np.isfinite(t) & np.all(np.isfinite(f), axis=(1, 2)) & ((q == 0) | (q == 2048)) & (sky < max_sky_e_per_px)
            tg, fg, qg, sg = t[g], f[g], q[g], sky[g]
            if len(tg) < 40:
                results.append({"sector": sec, "status": "TOO_SHORT", "n_clean": int(len(tg)), "hits": []})
                continue

            # 2D linear sky plane subtraction per cadence
            A = np.column_stack([np.ones(int(np.sum(sk))), xx[sk], yy[sk]])
            ap3 = np.empty(len(tg), dtype=np.float64)
            for i in range(len(tg)):
                coef, *_ = np.linalg.lstsq(A, fg[i][sk], rcond=None)
                plane = coef[0] + coef[1] * xx + coef[2] * yy
                ap3[i] = float(np.sum((fg[i] - plane)[c3]))

            dt_med = float(np.median(np.diff(tg)))
            min_in = max(4, int(round(0.18 / max(dt_med, 1e-4))))
            hits = []
            for tc in np.arange(tg.min() + 0.2, tg.max() - 0.2, 0.12):
                mi = np.abs(tg - tc) <= 0.16
                mo = (np.abs(tg - tc) > 0.35) & (np.abs(tg - tc) < 1.3)
                if np.sum(mi) >= min_in and np.sum(mo) >= min_in * 2:
                    has_l = np.sum((tg - tc < -0.35) & mo) >= min_in
                    has_r = np.sum((tg - tc > 0.35) & mo) >= min_in
                    if has_l and has_r:
                        c1, c0 = np.polyfit(tg[mo] - tc, ap3[mo], 1)
                        lc = ap3 / (c0 + c1 * (tg - tc))
                    else:
                        lc = ap3 / np.median(ap3[mo])
                    dp = float((1.0 - np.median(lc[mi])) * 1e6)
                    mad = float(1.4826 * np.median(np.abs(lc[mo] - 1.0)) * 1e6)
                    snr = dp / (mad / np.sqrt(np.sum(mi)) + 1e-9)
                    if dp >= min_depth_ppm and snr >= min_snr:
                        hits.append(
                            {
                                "t0_btjd": round(float(tc), 4),
                                "depth_ppm": round(dp, 0),
                                "snr": round(float(snr), 1),
                                "n_in": int(np.sum(mi)),
                                "n_q2048_in": int(np.sum(qg[mi] == 2048)),
                                "sky_med": round(float(np.median(sg[mi])), 1),
                            }
                        )
            clustered = []
            for h in sorted(hits, key=lambda z: -z["snr"]):
                if all(abs(h["t0_btjd"] - c["t0_btjd"]) > 0.6 for c in clustered):
                    clustered.append(h)
            results.append(
                {
                    "sector": sec,
                    "status": "OK",
                    "n_clean": int(len(tg)),
                    "n_q2048_kept": int(np.sum(qg == 2048)),
                    "span": [round(float(tg.min()), 2), round(float(tg.max()), 2)],
                    "hits": sorted(clustered, key=lambda z: z["t0_btjd"]),
                }
            )
        except Exception as e:
            results.append({"sector": sec, "status": f"ERR: {e}", "hits": []})
    return results
