"""Diagnostic vetting figure generator for TESS single-transit candidates."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .detector import TransitCandidate, trapezoid_model


def _bin_xy(t: np.ndarray, y: np.ndarray, bin_width: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    if len(t) == 0:
        return np.array([]), np.array([]), np.array([])
    t0, t1 = float(np.min(t)), float(np.max(t))
    n = max(1, int(np.ceil((t1 - t0) / bin_width)))
    edges = np.linspace(t0, t1, n + 1)
    bx, by, be = [], [], []
    for i in range(n):
        m = (t >= edges[i]) & (t < edges[i + 1]) & np.isfinite(y)
        if np.sum(m) >= 2:
            vals = y[m]
            bx.append(float(np.mean(t[m])))
            by.append(float(np.median(vals)))
            be.append(float(1.4826 * np.median(np.abs(vals - np.median(vals))) / np.sqrt(len(vals))))
    return np.array(bx), np.array(by), np.array(be)


def plot_candidate_report(
    cand: TransitCandidate,
    diag: dict[str, Any],
    out_path: str | Path,
    title_prefix: str = "",
) -> Path:
    """Save a 5-panel automated vetting figure for a single-transit candidate."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    time = diag["time"]
    flux = diag["flux"]
    sap_flux = diag.get("sap_flux")
    sap_bkg = diag.get("sap_bkg")
    cx = diag.get("mom_centr1")
    cy = diag.get("mom_centr2")

    t0 = cand.t0_btjd
    dur_d = cand.duration_hr / 24.0
    half_win = min(3.0, max(0.55, 2.8 * dur_d))

    fig = plt.figure(figsize=(14, 11), dpi=140, facecolor="white")
    gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 1.25, 1.0], hspace=0.36, wspace=0.25)

    # Header summary
    tier_color = {"PASS_A": "#15803d", "PASS_B": "#b45309", "REJECT": "#b91c1c"}.get(cand.tier, "#334155")
    rp_str = (
        f"Rp≈{cand.r_planet_rearth:.1f} R⊕ ({cand.r_planet_rjup:.2f} Rj)"
        if cand.r_planet_rearth is not None
        else "Rp=N/A"
    )
    p_str = f"Pest≈{cand.est_period_days:.0f} d" if cand.est_period_days is not None else "Pest=N/A"
    star_str = []
    if cand.tmag is not None:
        star_str.append(f"Tmag={cand.tmag:.2f}")
    if cand.teff_k is not None:
        star_str.append(f"Teff={cand.teff_k:.0f}K")
    if cand.r_star_rsun is not None:
        star_str.append(f"R*={cand.r_star_rsun:.2f}R☉")
    star_meta = " | ".join(star_str) if star_str else "No TIC stellar params"
    flags_str = ", ".join(cand.flags) if cand.flags else "NONE (Clean)"

    prefix = f"{title_prefix} — " if title_prefix else ""
    fig.suptitle(
        f"{prefix}TIC {cand.tic_id} (Sector {cand.sector})  [{cand.tier} | Score {cand.score:.1f}]",
        fontsize=14,
        fontweight="bold",
        color=tier_color,
        y=0.975,
    )
    fig.text(
        0.5,
        0.942,
        f"t0={t0:.4f} BTJD | Depth={cand.depth_ppm:.0f} ppm ({cand.depth*100:.3f}%) | "
        f"Dur={cand.duration_hr:.2f} hr | {rp_str} | {p_str} | {star_meta}\n"
        f"SNR_red={cand.snr_red:.1f}, SNR_white={cand.snr_white:.1f}, FlatRatio={cand.flat_ratio:.2f}, "
        f"DipsInSector={cand.n_dips_in_sector} | Flags: {flags_str}",
        ha="center",
        va="top",
        fontsize=9.5,
        color="#1e293b",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#f8fafc", edgecolor="#cbd5e1"),
    )

    # Panel 1: Full-sector detrended light curve
    ax1 = fig.add_subplot(gs[0, :])
    ax1.plot(time, flux, ".", color="#64748b", markersize=1.6, alpha=0.45, rasterized=True)
    bx_full, by_full, _ = _bin_xy(time, flux, bin_width=1.0 / 24.0)
    if len(bx_full) > 0:
        ax1.plot(bx_full, by_full, "-", color="#0f172a", linewidth=0.9, alpha=0.85, label="1-hr binned")
    ax1.axvspan(t0 - 0.5 * dur_d, t0 + 0.5 * dur_d, color="#f59e0b", alpha=0.35, label="Detected transit")
    ax1.axvline(t0, color="#dc2626", linestyle="--", linewidth=1.1)
    y_lo = min(1.0 - cand.depth * 1.8, float(np.nanpercentile(flux, 0.2)))
    y_hi = max(1.0 + cand.depth * 0.8, float(np.nanpercentile(flux, 99.8)))
    ax1.set_ylim(y_lo, y_hi)
    ax1.set_title("1. Full-Sector Detrended PDCSAP Light Curve", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("Time (BTJD - days)")
    ax1.set_ylabel("Normalized Flux")
    ax1.grid(alpha=0.25)
    ax1.legend(loc="lower right", fontsize=8.5)

    # Local window slice
    wmask = np.abs(time - t0) <= half_win
    dt_hr = (time[wmask] - t0) * 24.0
    fw = flux[wmask]

    # Panel 2: Zoomed transit + trapezoid fit
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.plot(dt_hr, fw, ".", color="#94a3b8", markersize=3.0, alpha=0.55, label="2-min cadence")
    bin_hr = max(0.25, min(1.0, cand.duration_hr / 14.0))
    bx_z, by_z, be_z = _bin_xy(dt_hr, fw, bin_width=bin_hr)
    if len(bx_z) > 0:
        ax2.errorbar(bx_z, by_z, yerr=be_z, fmt="o", color="#1d4ed8", markersize=4.5, elinewidth=1.0, capsize=2, label=f"{bin_hr*60:.0f}-min bin")
    t_mod = np.linspace(t0 - half_win, t0 + half_win, 500)
    f_mod = trapezoid_model(t_mod, t0, cand.depth, dur_d, cand.flat_ratio, 1.0)
    ax2.plot((t_mod - t0) * 24.0, f_mod, "-", color="#dc2626", linewidth=2.2, label="Trapezoid fit")
    ax2.axvspan(-0.5 * cand.duration_hr, 0.5 * cand.duration_hr, color="#fef3c7", alpha=0.45, zorder=0)
    ax2.set_title(f"2. Zoomed Transit (SymDiff={cand.symmetry_diff:.2f}, Step={cand.baseline_step:.2f})", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Time from mid-transit (hours)")
    ax2.set_ylabel("Normalized Flux")
    ax2.grid(alpha=0.25)
    ax2.legend(loc="lower right", fontsize=8.2)

    # Panel 3: Raw SAP vs Detrended PDCSAP consistency check
    ax3 = fig.add_subplot(gs[1, 1])
    if sap_flux is not None and np.any(np.isfinite(sap_flux[wmask])):
        sw = sap_flux[wmask]
        oot = np.abs(dt_hr) > 0.7 * cand.duration_hr
        med_s = float(np.nanmedian(sw[oot])) if np.any(oot & np.isfinite(sw)) else float(np.nanmedian(sw))
        sw_norm = sw / med_s if med_s > 0 else sw
        ax3.plot(dt_hr, sw_norm, ".", color="#0d9488", markersize=2.6, alpha=0.45, label="Raw SAP_FLUX")
        bxs, bys, _ = _bin_xy(dt_hr, sw_norm, bin_width=bin_hr)
        if len(bxs) > 0:
            ax3.plot(bxs, bys, "-o", color="#0f766e", markersize=3.5, linewidth=1.3, label="SAP binned")
        ax3.plot((t_mod - t0) * 24.0, f_mod, "--", color="#dc2626", linewidth=1.5, alpha=0.85, label="PDCSAP model")
        ratio_txt = f"{cand.sap_depth_ratio:.2f}" if cand.sap_depth_ratio is not None else "N/A"
        ax3.set_title(f"3. Raw SAP vs PDCSAP Check (SAP/PDC ratio={ratio_txt})", fontsize=10.5, fontweight="bold")
        ax3.legend(loc="lower right", fontsize=8.2)
    else:
        ax3.text(0.5, 0.5, "SAP_FLUX not available", ha="center", va="center", transform=ax3.transAxes)
        ax3.set_title("3. Raw SAP vs PDCSAP Check", fontsize=10.5, fontweight="bold")
    ax3.axvspan(-0.5 * cand.duration_hr, 0.5 * cand.duration_hr, color="#fef3c7", alpha=0.45, zorder=0)
    ax3.set_xlabel("Time from mid-transit (hours)")
    ax3.set_ylabel("Normalized SAP Flux")
    ax3.grid(alpha=0.25)

    # Panel 4: Background flux check
    ax4 = fig.add_subplot(gs[2, 0])
    if sap_bkg is not None and np.any(np.isfinite(sap_bkg[wmask])):
        bw = sap_bkg[wmask]
        ax4.plot(dt_hr, bw, ".", color="#7c3aed", markersize=2.5, alpha=0.55)
        bxb, byb, _ = _bin_xy(dt_hr, bw, bin_width=bin_hr)
        if len(bxb) > 0:
            ax4.plot(bxb, byb, "-", color="#5b21b6", linewidth=1.3)
        bsig_txt = f"{cand.bkg_sigma:.2f}σ" if cand.bkg_sigma is not None else "N/A"
        ax4.set_title(f"4. Background Flux SAP_BKG (In-transit shift={bsig_txt})", fontsize=10.5, fontweight="bold")
    else:
        ax4.text(0.5, 0.5, "SAP_BKG not available", ha="center", va="center", transform=ax4.transAxes)
        ax4.set_title("4. Background Flux SAP_BKG", fontsize=10.5, fontweight="bold")
    ax4.axvspan(-0.5 * cand.duration_hr, 0.5 * cand.duration_hr, color="#fef3c7", alpha=0.45, zorder=0)
    ax4.set_xlabel("Time from mid-transit (hours)")
    ax4.set_ylabel("Background (e-/s)")
    ax4.grid(alpha=0.25)

    # Panel 5: Centroid shift check
    ax5 = fig.add_subplot(gs[2, 1])
    if cx is not None and cy is not None and np.any(np.isfinite(cx[wmask])) and np.any(np.isfinite(cy[wmask])):
        cxw = cx[wmask] - np.nanmedian(cx[wmask])
        cyw = cy[wmask] - np.nanmedian(cy[wmask])
        bxcx, bycx, _ = _bin_xy(dt_hr, cxw * 1000.0, bin_width=bin_hr)
        bxcy, bycy, _ = _bin_xy(dt_hr, cyw * 1000.0, bin_width=bin_hr)
        ax5.plot(dt_hr, cxw * 1000.0, ".", color="#2563eb", markersize=2.0, alpha=0.25)
        ax5.plot(dt_hr, cyw * 1000.0, ".", color="#ea580c", markersize=2.0, alpha=0.25)
        if len(bxcx) > 0:
            ax5.plot(bxcx, bycx, "-o", color="#1d4ed8", markersize=3.0, linewidth=1.2, label="ΔX (col)")
        if len(bxcy) > 0:
            ax5.plot(bxcy, bycy, "-o", color="#c2410c", markersize=3.0, linewidth=1.2, label="ΔY (row)")
        c_txt = (
            f"{cand.centroid_shift_px*1000:.1f} mpx ({cand.centroid_shift_sigma:.1f}σ)"
            if cand.centroid_shift_px is not None and cand.centroid_shift_sigma is not None
            else "N/A"
        )
        ax5.set_title(f"5. Centroid Shift Check (Δr={c_txt})", fontsize=10.5, fontweight="bold")
        ax5.legend(loc="upper right", fontsize=8.2)
    else:
        ax5.text(0.5, 0.5, "Centroid columns not available", ha="center", va="center", transform=ax5.transAxes)
        ax5.set_title("5. Centroid Shift Check", fontsize=10.5, fontweight="bold")
    ax5.axvspan(-0.5 * cand.duration_hr, 0.5 * cand.duration_hr, color="#fef3c7", alpha=0.45, zorder=0)
    ax5.set_xlabel("Time from mid-transit (hours)")
    ax5.set_ylabel("Centroid offset (milli-pixels)")
    ax5.grid(alpha=0.25)

    fig.subplots_adjust(top=0.87, bottom=0.06, left=0.07, right=0.97)
    fig.savefig(out_path, dpi=140)
    plt.close(fig)
    return out_path
