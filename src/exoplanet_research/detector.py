"""Single-transit exoplanet detection and automated vetting engine for NASA TESS light curves."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

import numpy as np
import pandas as pd
from scipy.interpolate import interp1d
from scipy.ndimage import median_filter
from scipy.optimize import least_squares
from scipy.signal import savgol_filter


@dataclass
class TransitCandidate:
    tic_id: int
    sector: int
    t0_btjd: float
    depth: float
    depth_ppm: float
    duration_hr: float
    flat_ratio: float
    snr_red: float
    snr_white: float
    delta_chi2: float
    n_in_transit: int
    n_dips_in_sector: int
    symmetry_diff: float
    baseline_step: float
    sap_depth_ratio: float | None
    bkg_sigma: float | None
    centroid_shift_px: float | None
    centroid_shift_sigma: float | None
    near_gap: bool
    lc_scatter_ppm: float
    # Stellar & implied planetary properties (populated when TIC params provided)
    tmag: float | None = None
    teff_k: float | None = None
    r_star_rsun: float | None = None
    m_star_msun: float | None = None
    contratio: float | None = None
    r_planet_rearth: float | None = None
    r_planet_rjup: float | None = None
    est_period_days: float | None = None
    # Vetting summary
    tier: str = "UNVETTED"
    flags: list[str] = field(default_factory=list)
    score: float = 0.0
    core_coverage: float | None = None
    left_coverage: float | None = None
    right_coverage: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _to_float_array(col: Any) -> np.ndarray | None:
    """Safely convert astropy Column / MaskedArray / Quantity to float64 ndarray with NaN for masked."""
    if col is None:
        return None
    if hasattr(col, "value"):
        col = col.value
    if np.ma.isMaskedArray(col):
        arr = np.ma.filled(col.astype(np.float64), np.nan)
    else:
        arr = np.asarray(col, dtype=np.float64)
    return arr


def _mad_sigma(x: np.ndarray) -> float:
    x = x[np.isfinite(x)]
    if len(x) < 5:
        return np.nan
    med = np.median(x)
    mad = np.median(np.abs(x - med))
    return float(1.4826 * mad)


def trapezoid_model(
    t: np.ndarray,
    t0: float,
    depth: float,
    duration: float,
    flat_ratio: float,
    baseline: float,
) -> np.ndarray:
    """Symmetric trapezoid transit model.

    Parameters
    ----------
    t : array of times (days)
    t0 : mid-transit time (days)
    depth : fractional depth (> 0)
    duration : full duration T14 (days)
    flat_ratio : T23 / T14 in [0, 0.98]
    baseline : out-of-transit flux level (~1.0)
    """
    half_full = max(duration * 0.5, 1e-5)
    half_flat = half_full * np.clip(flat_ratio, 0.0, 0.98)
    dt = np.abs(t - t0)

    model = np.full_like(t, baseline, dtype=np.float64)
    in_flat = dt <= half_flat
    model[in_flat] = baseline - depth

    ingress_width = half_full - half_flat
    if ingress_width > 1e-7:
        in_slope = (dt > half_flat) & (dt < half_full)
        frac = (half_full - dt[in_slope]) / ingress_width
        model[in_slope] = baseline - depth * frac

    return model


def split_segments(time: np.ndarray, max_gap_days: float = 0.35) -> list[tuple[int, int]]:
    """Split sorted timestamps into continuous segment index slices (start, end)."""
    if len(time) == 0:
        return []
    gaps = np.where(np.diff(time) > max_gap_days)[0]
    starts = np.concatenate([[0], gaps + 1])
    ends = np.concatenate([gaps + 1, [len(time)]])
    return [(int(s), int(e)) for s, e in zip(starts, ends)]


def _binned_medians(
    time: np.ndarray, flux: np.ndarray, edges: np.ndarray, *, min_points: int = 1,
    include_last: bool = False,
) -> np.ndarray:
    """Group finite samples once instead of scanning the whole series for every bin."""
    n = len(edges) - 1
    ids = np.searchsorted(edges, time, side="right") - 1
    if include_last:
        ids[time == edges[-1]] = n - 1
    valid = (ids >= 0) & (ids < n) & np.isfinite(flux)
    groups = pd.Series(flux[valid]).groupby(ids[valid], sort=False)
    medians = groups.median()
    if min_points > 1:
        medians = medians[groups.size() >= min_points]
    result = np.full(n, np.nan)
    result[medians.index.to_numpy(dtype=int)] = medians.to_numpy()
    return result


def detrend_segment_transit_preserving(
    t: np.ndarray,
    f: np.ndarray,
    wide_window_days: float = 3.5,
    fine_window_days: float = 1.6,
    bin_minutes: float = 15.0,
) -> tuple[np.ndarray, np.ndarray]:
    """Two-stage iterative detrending that preserves long single transits (up to ~24 hr).

    Stage 1: Compute a wide rolling median on a uniform binned grid so even a 24-hr transit
             does not bias the baseline; mask provisional deep negative excursions.
    Stage 2: Interpolate smoothly across masked dips using only out-of-transit points,
             then apply a finer Savitzky-Golay filter to remove stellar rotation/drift.
    """
    med0 = np.nanmedian(f)
    if not np.isfinite(med0) or med0 <= 0:
        return np.ones_like(f), np.ones_like(f)

    fn = f / med0
    span = float(t[-1] - t[0])
    if span < 0.8 or len(t) < 30:
        return fn, np.ones_like(f)

    dt_bin = bin_minutes / (60.0 * 24.0)
    n_bins = max(10, int(np.ceil(span / dt_bin)))
    edges = np.linspace(t[0], t[-1], n_bins + 1)
    centers = 0.5 * (edges[:-1] + edges[1:])

    binned = _binned_medians(t, fn, edges, include_last=True)

    valid = np.isfinite(binned)
    if np.sum(valid) < 8:
        return fn, np.ones_like(f)

    # Interpolate tiny internal gaps on the binned grid
    interp_init = np.interp(centers, centers[valid], binned[valid])

    # Stage 1: Wide rolling median (preserves up to ~24-hr dips)
    wide_pts = max(5, int(round(min(wide_window_days, span * 0.65) / dt_bin)))
    if wide_pts % 2 == 0:
        wide_pts += 1
    trend1 = median_filter(interp_init, size=wide_pts, mode="nearest")
    resid1 = interp_init - trend1
    sig1 = _mad_sigma(resid1[valid])
    if not np.isfinite(sig1) or sig1 <= 0:
        sig1 = 1e-4

    # Mask negative excursions (candidate transits) and strong upward flares
    neg_mask = resid1 < -2.8 * sig1
    pos_mask = resid1 > 4.0 * sig1
    bad = neg_mask | pos_mask
    # Dilate negative mask by ~3.5 hours on each side to protect ingress/egress
    pad_bins = max(1, int(round((3.5 / 24.0) / dt_bin)))
    if np.any(neg_mask):
        kernel = np.ones(2 * pad_bins + 1, dtype=int)
        dilated = np.convolve(neg_mask.astype(int), kernel, mode="same") > 0
        bad = bad | dilated
    # Dilate positive flare mask by ~2.5 hours on each side so decaying flare tails
    # do not pull the Savitzky-Golay baseline upward and create false adjacent dips.
    pad_pos = max(1, int(round((2.5 / 24.0) / dt_bin)))
    if np.any(pos_mask):
        kernel_pos = np.ones(2 * pad_pos + 1, dtype=int)
        dilated_pos = np.convolve(pos_mask.astype(int), kernel_pos, mode="same") > 0
        bad = bad | dilated_pos

    oot = valid & (~bad)
    if np.sum(oot) < 6:
        oot = valid

    # Stage 2: Interpolate strictly across OOT bins, then apply finer smoothing
    oot_interp = np.interp(centers, centers[oot], binned[oot])
    fine_pts = max(7, int(round(min(fine_window_days, span * 0.45) / dt_bin)))
    if fine_pts % 2 == 0:
        fine_pts += 1
    if fine_pts >= len(oot_interp):
        fine_pts = len(oot_interp) - (1 - len(oot_interp) % 2)
    if fine_pts >= 5:
        polyorder = 2 if fine_pts >= 7 else 1
        trend2 = savgol_filter(oot_interp, window_length=fine_pts, polyorder=polyorder, mode="nearest")
    else:
        trend2 = oot_interp

    # Evaluate smooth trend back at original cadences
    trend_fn = interp1d(centers, trend2, kind="linear", bounds_error=False, fill_value=(trend2[0], trend2[-1]))
    baseline = trend_fn(t)
    baseline = np.where(baseline > 0.1, baseline, 1.0)
    detrended = fn / baseline
    return detrended, baseline


def extract_lc_arrays(lc: Any) -> dict[str, np.ndarray | None]:
    """Extract clean sorted numpy arrays from a Lightkurve LightCurve object."""
    time = _to_float_array(lc.time.value if hasattr(lc.time, "value") else lc.time)
    if "pdcsap_flux" in lc.colnames:
        flux = _to_float_array(lc["pdcsap_flux"])
    else:
        flux = _to_float_array(lc.flux)

    sap = _to_float_array(lc["sap_flux"]) if "sap_flux" in lc.colnames else None
    bkg = _to_float_array(lc["sap_bkg"]) if "sap_bkg" in lc.colnames else None
    cx = _to_float_array(lc["mom_centr1"]) if "mom_centr1" in lc.colnames else None
    cy = _to_float_array(lc["mom_centr2"]) if "mom_centr2" in lc.colnames else None
    qual = _to_float_array(lc["quality"]) if "quality" in lc.colnames else None

    assert time is not None and flux is not None
    mask = np.isfinite(time) & np.isfinite(flux) & (flux > 0)
    if qual is not None:
        # Reject severe quality flags (lightkurve default mask already handles most on read)
        mask &= qual == 0

    order = np.argsort(time[mask])
    idx = np.where(mask)[0][order]

    def _sel(a: np.ndarray | None) -> np.ndarray | None:
        return a[idx] if a is not None else None

    return {
        "time": time[idx],
        "flux": flux[idx],
        "sap_flux": _sel(sap),
        "sap_bkg": _sel(bkg),
        "mom_centr1": _sel(cx),
        "mom_centr2": _sel(cy),
    }


def detrend_lightcurve(
    time: np.ndarray,
    flux: np.ndarray,
    max_gap_days: float = 0.35,
) -> tuple[np.ndarray, np.ndarray, list[tuple[int, int]]]:
    """Detrend full light curve segment by segment."""
    segments = split_segments(time, max_gap_days=max_gap_days)
    detrended = np.ones_like(flux, dtype=np.float64)
    baseline = np.ones_like(flux, dtype=np.float64)

    for s, e in segments:
        dt_seg, base_seg = detrend_segment_transit_preserving(time[s:e], flux[s:e])
        detrended[s:e] = dt_seg
        baseline[s:e] = base_seg

    return detrended, baseline, segments


def detect_single_transits(
    lc: Any,
    tic_id: int,
    sector: int,
    stellar_params: dict[str, Any] | None = None,
    durations_hr: tuple[float, ...] = (1.5, 2.5, 4.0, 6.0, 9.0, 13.0, 18.0, 24.0),
    min_snr_red: float = 6.5,
    min_snr_white: float = 8.0,
    min_depth: float = 0.0005,
    max_depth: float = 0.15,
    max_lc_scatter_ppm: float = 8000.0,
) -> tuple[list[TransitCandidate], dict[str, Any]]:
    """Run full single-transit detection and automated vetting on a TESS LightCurve.

    Returns (candidates, diagnostics_dict).
    """
    arr = extract_lc_arrays(lc)
    time = arr["time"]
    raw_flux = arr["flux"]
    assert time is not None and raw_flux is not None

    if len(time) < 200 or (time[-1] - time[0]) < 2.0:
        return [], {"status": "TOO_SHORT", "n_points": len(time)}

    flux, baseline, segments = detrend_lightcurve(time, raw_flux)

    # Estimate point-to-point scatter using first differences (immune to low-frequency variability)
    dt_med = float(np.median(np.diff(time)))
    pt_sigma = _mad_sigma(np.diff(flux)) / np.sqrt(2.0)
    overall_sigma = _mad_sigma(flux)
    lc_scatter_ppm = float(overall_sigma * 1e6) if np.isfinite(overall_sigma) else 1e6

    diag: dict[str, Any] = {
        "status": "OK",
        "n_points": len(time),
        "cadence_min": dt_med * 24.0 * 60.0,
        "lc_scatter_ppm": lc_scatter_ppm,
        "pt_sigma_ppm": pt_sigma * 1e6 if np.isfinite(pt_sigma) else np.nan,
        "time": time,
        "flux": flux,
        "raw_flux": raw_flux,
        "sap_flux": arr["sap_flux"],
        "sap_bkg": arr["sap_bkg"],
        "mom_centr1": arr["mom_centr1"],
        "mom_centr2": arr["mom_centr2"],
        "segments": segments,
    }

    if not np.isfinite(overall_sigma) or lc_scatter_ppm > max_lc_scatter_ppm:
        diag["status"] = "HIGH_VARIABILITY"
        return [], diag

    # Build a uniform 10-minute binned grid for fast multi-duration matched-filter search
    bin_min = max(10.0, dt_med * 24.0 * 60.0)
    dt_bin = bin_min / (60.0 * 24.0)
    t_start, t_end = float(time[0]), float(time[-1])
    n_bins = int(np.ceil((t_end - t_start) / dt_bin)) + 1
    grid_t = t_start + (np.arange(n_bins) + 0.5) * dt_bin

    bin_idx = np.clip(((time - t_start) / dt_bin).astype(int), 0, n_bins - 1)
    # Use mean of clipped flux per bin for fast vectorized binning
    clipped_flux = np.clip(flux, 1.0 - max_depth * 1.5, 1.0 + 5.0 * overall_sigma)
    bin_sum = np.bincount(bin_idx, weights=clipped_flux, minlength=n_bins)
    bin_cnt = np.bincount(bin_idx, minlength=n_bins)
    grid_valid = bin_cnt > 0
    grid_f = np.full(n_bins, np.nan)
    grid_f[grid_valid] = bin_sum[grid_valid] / bin_cnt[grid_valid]

    # Prefix sums for O(N) sliding window statistics
    f_zero = np.where(grid_valid, grid_f, 0.0)
    v_int = grid_valid.astype(np.int32)
    cs_f = np.concatenate([[0.0], np.cumsum(f_zero)])
    cs_v = np.concatenate([[0], np.cumsum(v_int)])

    def _window_mean_and_count(start_idx: np.ndarray, end_idx: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        s = np.clip(start_idx, 0, n_bins)
        e = np.clip(end_idx, 0, n_bins)
        cnt = cs_v[e] - cs_v[s]
        tot = cs_f[e] - cs_f[s]
        mean = np.where(cnt > 0, tot / np.maximum(cnt, 1), np.nan)
        return mean, cnt

    raw_peaks: list[dict[str, Any]] = []
    idx_arr = np.arange(n_bins)

    for dur_hr in durations_hr:
        dur_days = dur_hr / 24.0
        w = max(3, int(round(dur_days / dt_bin)))
        half_w = w // 2
        w_eff = 2 * half_w + 1

        # In-transit box [i - half_w, i + half_w + 1)
        in_mean, in_cnt = _window_mean_and_count(idx_arr - half_w, idx_arr + half_w + 1)

        # Left and right local baseline shoulders: [0.85*D, 2.1*D] from center
        sh_in = max(half_w + 2, int(round(0.85 * w_eff)))
        sh_out = max(sh_in + 4, int(round(2.1 * w_eff)))
        l_mean, l_cnt = _window_mean_and_count(idx_arr - sh_out, idx_arr - sh_in)
        r_mean, r_cnt = _window_mean_and_count(idx_arr + sh_in + 1, idx_arr + sh_out + 1)

        min_in = max(3, int(np.ceil(0.65 * w_eff)))
        min_sh = max(3, int(np.ceil(0.35 * (sh_out - sh_in))))

        good = (in_cnt >= min_in) & (l_cnt >= min_sh) & (r_cnt >= min_sh)
        if np.sum(good) < 20:
            continue

        local_base = 0.5 * (l_mean + r_mean)
        depth_arr = np.where(good, local_base - in_mean, np.nan)

        # Empirical red-noise sigma at this exact duration scale
        sig_red = _mad_sigma(depth_arr[good])
        if not np.isfinite(sig_red) or sig_red <= 0:
            continue

        snr_red_arr = depth_arr / sig_red
        # Find local maxima exceeding threshold
        cand_mask = (
            good
            & (snr_red_arr >= min_snr_red)
            & (depth_arr >= min_depth)
            & (depth_arr <= max_depth)
        )
        if not np.any(cand_mask):
            continue

        # Greedy peak extraction at this duration
        working_snr = np.where(cand_mask, snr_red_arr, -np.inf)
        suppression = max(w_eff, 6)
        while True:
            best_i = int(np.argmax(working_snr))
            best_snr = float(working_snr[best_i])
            if not np.isfinite(best_snr) or best_snr < min_snr_red:
                break
            raw_peaks.append(
                {
                    "t0": float(grid_t[best_i]),
                    "dur_hr": float(dur_hr),
                    "depth": float(depth_arr[best_i]),
                    "snr_red": best_snr,
                    "sig_red": float(sig_red),
                }
            )
            lo = max(0, best_i - suppression)
            hi = min(n_bins, best_i + suppression + 1)
            working_snr[lo:hi] = -np.inf

    if not raw_peaks:
        return [], diag

    # Merge overlapping peaks across different durations, keeping highest snr_red
    raw_peaks.sort(key=lambda p: p["snr_red"], reverse=True)
    merged: list[dict[str, Any]] = []
    for pk in raw_peaks:
        overlap = False
        for m in merged:
            sep_hr = abs(pk["t0"] - m["t0"]) * 24.0
            if sep_hr < max(pk["dur_hr"], m["dur_hr"]) * 1.1:
                overlap = True
                break
        if not overlap:
            merged.append(pk)

    n_dips_in_sector = len(merged)

    # Full-cadence trapezoid fitting & automated vetting on top merged peaks (up to 5)
    candidates: list[TransitCandidate] = []
    for pk in merged[:5]:
        cand = _fit_and_vet_candidate(
            pk=pk,
            tic_id=tic_id,
            sector=sector,
            time=time,
            flux=flux,
            raw_flux=raw_flux,
            sap_flux=arr["sap_flux"],
            sap_bkg=arr["sap_bkg"],
            mom_centr1=arr["mom_centr1"],
            mom_centr2=arr["mom_centr2"],
            segments=segments,
            cadence_days=dt_med,
            pt_sigma=pt_sigma,
            n_dips_in_sector=n_dips_in_sector,
            lc_scatter_ppm=lc_scatter_ppm,
            stellar_params=stellar_params,
            min_snr_white=min_snr_white,
            min_depth=min_depth,
            max_depth=max_depth,
        )
        if cand is not None:
            candidates.append(cand)

    candidates.sort(key=lambda c: c.score, reverse=True)
    return candidates, diag


def _fit_and_vet_candidate(
    pk: dict[str, Any],
    tic_id: int,
    sector: int,
    time: np.ndarray,
    flux: np.ndarray,
    raw_flux: np.ndarray,
    sap_flux: np.ndarray | None,
    sap_bkg: np.ndarray | None,
    mom_centr1: np.ndarray | None,
    mom_centr2: np.ndarray | None,
    segments: list[tuple[int, int]],
    cadence_days: float,
    pt_sigma: float,
    n_dips_in_sector: int,
    lc_scatter_ppm: float,
    stellar_params: dict[str, Any] | None,
    min_snr_white: float,
    min_depth: float,
    max_depth: float,
) -> TransitCandidate | None:
    t0_init = pk["t0"]
    dur_init = pk["dur_hr"] / 24.0
    depth_init = pk["depth"]

    half_win = min(3.0, max(0.6, 3.0 * dur_init))
    win_mask = np.abs(time - t0_init) <= half_win
    t_win = time[win_mask]
    f_win = flux[win_mask]
    if len(t_win) < 30:
        return None

    # Clip extreme positive flare points in fitting window
    local_sig = _mad_sigma(f_win)
    if not np.isfinite(local_sig) or local_sig <= 0:
        local_sig = pt_sigma if np.isfinite(pt_sigma) and pt_sigma > 0 else 1e-4
    fit_mask = f_win < (1.0 + 4.5 * local_sig)
    t_fit = t_win[fit_mask]
    f_fit = f_win[fit_mask]
    if len(t_fit) < 25:
        return None

    # Trapezoid nonlinear least-squares fit (cap duration at 28 hr to avoid multi-day starspot waves)
    x0 = np.array([t0_init, depth_init, dur_init, 0.5, 1.0])
    lb = np.array([t0_init - dur_init, min_depth * 0.5, 0.03, 0.0, 0.98])
    ub = np.array([t0_init + dur_init, max_depth * 1.3, min(1.17, dur_init * 2.2), 0.95, 1.02])
    x0 = np.clip(x0, lb + 1e-6, ub - 1e-6)

    def _resid(params: np.ndarray) -> np.ndarray:
        return (f_fit - trapezoid_model(t_fit, *params)) / max(pt_sigma, 1e-5)

    fit_warning = None
    try:
        res = least_squares(_resid, x0, bounds=(lb, ub), loss="soft_l1", max_nfev=300)
        t0_best, depth_best, dur_best, flat_best, base_best = [float(v) for v in res.x]
        if not res.success:
            fit_warning = "FIT_FAILED"
        elif np.any(res.active_mask[:3]):
            fit_warning = "FIT_AT_BOUND"
    except (ValueError, RuntimeError, FloatingPointError, np.linalg.LinAlgError):
        fit_warning = "FIT_FAILED"
        t0_best, depth_best, dur_best, flat_best, base_best = t0_init, depth_init, dur_init, 0.5, 1.0

    # Evaluate transit fit improvement
    mod_best = trapezoid_model(t_fit, t0_best, depth_best, dur_best, flat_best, base_best)
    base_only = np.median(f_fit)
    chi2_flat = float(np.sum(((f_fit - base_only) / max(pt_sigma, 1e-5)) ** 2))
    chi2_mod = float(np.sum(((f_fit - mod_best) / max(pt_sigma, 1e-5)) ** 2))
    delta_chi2 = max(0.0, chi2_flat - chi2_mod)

    in_mask = np.abs(t_win - t0_best) <= 0.5 * dur_best
    n_in = int(np.sum(in_mask))
    if n_in < 10:
        return None

    snr_white = float(depth_best / (max(pt_sigma, 1e-6) / np.sqrt(n_in)))
    if snr_white < min_snr_white or depth_best < min_depth:
        return None

    # Re-scale red-noise SNR using fitted depth
    snr_red = float(depth_best / max(pk["sig_red"], 1e-6))

    # 1. Near gap / orbit edge check
    # A fitted midpoint can itself fall between two segments.
    near_gap = True
    for s, e in segments:
        seg_start = time[s]
        seg_end = time[e - 1]
        if seg_start <= t0_best <= seg_end:
            near_gap = min(t0_best - seg_start, seg_end - t0_best) - 0.5 * dur_best < 0.15
            break
    # Also check for internal gaps > 0.12 days inside transit window
    t_in_sorted = np.sort(t_win[in_mask])
    if len(t_in_sorted) > 1 and np.max(np.diff(t_in_sorted)) > max(0.12, 0.35 * dur_best):
        near_gap = True

    # 2. Symmetry and baseline step checks
    left_in = (t_win >= t0_best - 0.5 * dur_best) & (t_win < t0_best)
    right_in = (t_win >= t0_best) & (t_win <= t0_best + 0.5 * dur_best)
    left_sh = (t_win >= t0_best - 2.2 * dur_best) & (t_win <= t0_best - 0.7 * dur_best)
    right_sh = (t_win >= t0_best + 0.7 * dur_best) & (t_win <= t0_best + 2.2 * dur_best)

    if np.sum(left_in) >= 3 and np.sum(right_in) >= 3:
        l_dep = base_best - float(np.median(f_win[left_in]))
        r_dep = base_best - float(np.median(f_win[right_in]))
        symmetry_diff = abs(l_dep - r_dep) / max(depth_best, 1e-6)
    else:
        symmetry_diff = 1.0

    if np.sum(left_sh) >= 5 and np.sum(right_sh) >= 5:
        baseline_step = abs(float(np.median(f_win[left_sh])) - float(np.median(f_win[right_sh]))) / max(depth_best, 1e-6)
    else:
        baseline_step = 1.0

    # 2b. Core-dip check: ensure the middle of the transit is actually dimmed (kills pulsator double-trough triggers!)
    core_in = np.abs(t_win - t0_best) <= 0.18 * dur_best
    # Measure support at native cadence after fitting. A few samples per 10-min
    # bin can satisfy the coarse search even when most exposures are missing.
    n_core = int(np.sum(core_in))

    def coverage(count: int, width: float) -> float:
        return min(1.0, count * cadence_days / width)

    core_coverage = coverage(n_core, 0.36 * dur_best)
    left_coverage = coverage(int(np.sum(left_sh)), 1.5 * dur_best)
    right_coverage = coverage(int(np.sum(right_sh)), 1.5 * dur_best)
    core_depth_ratio = None
    if n_core >= 4:
        core_depth = base_best - float(np.median(f_win[core_in]))
        core_depth_ratio = float(core_depth / max(depth_best, 1e-6))

    # Helper: fit polynomial trend to OOT points so smooth drift doesn't mimic an in-transit jump
    def _oot_poly_residual(
        t_arr: np.ndarray, y_arr: np.ndarray, oot_m: np.ndarray, in_m: np.ndarray, deg: int = 1
    ) -> tuple[float, float, float] | None:
        valid_oot = oot_m & np.isfinite(y_arr)
        valid_in = in_m & np.isfinite(y_arr)
        if np.sum(valid_oot) < 10 or np.sum(valid_in) < 5:
            return None
        t_o = t_arr[valid_oot] - t0_best
        y_o = y_arr[valid_oot]
        t_i = t_arr[valid_in] - t0_best
        y_i = y_arr[valid_in]
        use_deg = deg if (np.ptp(t_o) > 1e-4 and np.sum(valid_oot) >= 30) else (1 if np.ptp(t_o) > 1e-4 else 0)
        if use_deg >= 1:
            coeffs = np.polyfit(t_o, y_o, use_deg)
            oot_res = y_o - np.polyval(coeffs, t_o)
            in_res = y_i - np.polyval(coeffs, t_i)
            base_val = float(coeffs[-1])
        else:
            base_val = float(np.median(y_o))
            oot_res = y_o - base_val
            in_res = y_i - base_val
        shift = float(np.median(in_res))
        sig_oot = _mad_sigma(oot_res)
        return shift, sig_oot, base_val

    # 3. SAP vs PDCSAP consistency check (quadratic OOT baseline removes smooth SAP ramps cleanly)
    sap_depth_ratio: float | None = None
    if sap_flux is not None:
        sap_win = sap_flux[win_mask]
        oot_mask = left_sh | right_sh
        sap_res = _oot_poly_residual(t_win, sap_win, oot_mask, in_mask, deg=2)
        if sap_res is not None:
            shift_s, _, base_s = sap_res
            if base_s > 0:
                sap_depth = -shift_s / base_s
                sap_depth_ratio = float(sap_depth / max(depth_best, 1e-6))

    # 4. Background flux (SAP_BKG) spike & unsubtracted asteroid-photobomb check
    bkg_sigma: float | None = None
    asteroid_bkg_artifact = False
    if sap_bkg is not None:
        bkg_win = sap_bkg[win_mask]
        oot_mask = left_sh | right_sh
        bkg_res = _oot_poly_residual(t_win, bkg_win, oot_mask, in_mask, deg=1)
        if bkg_res is not None:
            shift_b, sig_b, _ = bkg_res
            if np.isfinite(sig_b) and sig_b > 0:
                bkg_sigma = float(abs(shift_b) / sig_b)
            # If background exhibits a sharp localized bump above its smooth quadratic curve
            # AND unsubtracted (SAP_FLUX + SAP_BKG) fails to drop (canceling out the star dip
            # on a passing asteroid), flag ASTEROID_BKG_ARTIFACT. Exclude huge smooth bright-star
            # Earth-shine ramps (where |d_tot| >> |d_sap| on bright stars with med_sap > 500 e-/s).
            if sap_flux is not None:
                bkg_q = _oot_poly_residual(t_win, bkg_win, oot_mask, in_mask, deg=2)
                if bkg_q is not None:
                    shift_bq, sig_bq, _ = bkg_q
                    if shift_bq > 0 and np.isfinite(sig_bq) and sig_bq > 0 and (shift_bq / sig_bq) > 2.5:
                        sap_q = _oot_poly_residual(t_win, sap_flux[win_mask], oot_mask, in_mask, deg=2)
                        tot_q = _oot_poly_residual(t_win, sap_flux[win_mask] + bkg_win, oot_mask, in_mask, deg=2)
                        if sap_q is not None and tot_q is not None:
                            d_sap_e, _, base_sap_e = sap_q
                            d_tot_e = tot_q[0]
                            if d_sap_e < 0 and shift_bq > 0.70 * abs(d_sap_e):
                                if (-0.25 * abs(d_sap_e) <= d_tot_e <= 0.85 * abs(d_sap_e)) or (
                                    base_sap_e < 500.0 and d_tot_e > -0.25 * abs(d_sap_e)
                                ):
                                    asteroid_bkg_artifact = True

    # 5. Centroid shift & momentum-dump step check (MOM_CENTR1, MOM_CENTR2)
    centroid_shift_px: float | None = None
    centroid_shift_sigma: float | None = None
    momentum_dump_step_px: float | None = None
    if mom_centr1 is not None and mom_centr2 is not None:
        cx_w = mom_centr1[win_mask]
        cy_w = mom_centr2[win_mask]
        oot_mask = (left_sh | right_sh) & np.isfinite(cx_w) & np.isfinite(cy_w)
        in_c_mask = in_mask & np.isfinite(cx_w) & np.isfinite(cy_w)
        res_x = _oot_poly_residual(t_win, cx_w, oot_mask, in_c_mask, deg=1)
        res_y = _oot_poly_residual(t_win, cy_w, oot_mask, in_c_mask, deg=1)
        if res_x is not None and res_y is not None:
            dx, sig_x, _ = res_x
            dy, sig_y, _ = res_y
            n_in_c = max(1, int(np.sum(in_c_mask)))
            sx = sig_x / np.sqrt(n_in_c)
            sy = sig_y / np.sqrt(n_in_c)
            centroid_shift_px = float(np.hypot(dx, dy))
            if np.isfinite(sx) and np.isfinite(sy) and sx > 0 and sy > 0:
                centroid_shift_sigma = float(np.hypot(dx / sx, dy / sy))

        # Detect sudden spacecraft momentum-dump centroid jumps inside [t0 - 1.1*D, t0 + 1.1*D]
        near_m = (np.abs(t_win - t0_best) <= 1.1 * dur_best) & np.isfinite(cx_w) & np.isfinite(cy_w)
        if np.sum(near_m) >= 30:
            tn = t_win[near_m]
            cxn = cx_w[near_m]
            cyn = cy_w[near_m]
            # Bin into 1-hour medians and look for a sudden step jump > 8 mpx between adjacent hours
            nb = max(3, int(np.floor((tn[-1] - tn[0]) * 24.0)))
            edges = np.linspace(tn[0], tn[-1], nb + 1)
            bx, by = [], []
            for bi in range(nb):
                bm = (tn >= edges[bi]) & (tn < edges[bi + 1])
                if np.sum(bm) >= 5:
                    bx.append(float(np.median(cxn[bm])))
                    by.append(float(np.median(cyn[bm])))
            if len(bx) >= 3:
                step_r = np.hypot(np.diff(bx), np.diff(by))
                momentum_dump_step_px = float(np.max(step_r))

    # 6. Stellar & physical planet estimates
    tmag = teff_k = r_star = m_star = contratio = None
    r_planet_rearth = r_planet_rjup = est_period_days = None

    if stellar_params:
        tmag = _safe_float(stellar_params.get("Tmag"))
        teff_k = _safe_float(stellar_params.get("Teff"))
        r_star = _safe_float(stellar_params.get("rad"))
        m_star = _safe_float(stellar_params.get("mass"))
        contratio = _safe_float(stellar_params.get("contratio"))

        if r_star is not None and r_star > 0:
            # 1 R_sun = 109.076 R_earth; 1 R_jup = 11.209 R_earth
            r_planet_rearth = float(r_star * np.sqrt(depth_best) * 109.076)
            r_planet_rjup = float(r_planet_rearth / 11.209)

        if r_star is not None and m_star is not None and r_star > 0 and m_star > 0:
            rho_ratio = m_star / (r_star**3)  # rho_* / rho_sun
            dur_hr_best = dur_best * 24.0
            # Central circular orbit estimate: T14 ~ 13.0 hr * (P/365.25d)^(1/3) * (rho_sun/rho_*)^(1/3)
            est_period_days = float(365.25 * ((dur_hr_best / 13.0) ** 3) * rho_ratio)

    # 7. Automated Vetting Rules & Tier Assignment
    flags: list[str] = []
    hard_reject = False

    if near_gap:
        flags.append("NEAR_GAP_EDGE")
        hard_reject = True
    if fit_warning:
        flags.append(fit_warning)
        if fit_warning == "FIT_FAILED":
            hard_reject = True
    sparse_core = core_depth_ratio is None or core_coverage < 0.5
    sparse_baseline = min(left_coverage, right_coverage) < 0.35
    if sparse_core:
        flags.append("SPARSE_CORE")
    if sparse_baseline:
        flags.append("SPARSE_BASELINE")
    if core_depth_ratio is not None and core_depth_ratio < 0.35:
        flags.append("CENTER_PEAK_PULSATOR")
        hard_reject = True
    if symmetry_diff > 0.55:
        flags.append("ASYMMETRIC")
        hard_reject = True
    elif symmetry_diff > 0.35:
        flags.append("SLIGHT_ASYMMETRY")
    if baseline_step > 0.50:
        flags.append("BASELINE_STEP")
        hard_reject = True
    if sap_depth_ratio is not None and (sap_depth_ratio < 0.38 or sap_depth_ratio > 3.5):
        flags.append("SAP_MISMATCH")
        hard_reject = True
    if dur_best * 24.0 > 26.0 and flat_best < 0.65:
        flags.append("LONG_ROTATION_WAVE")
        hard_reject = True

    # Reject periodic starspot rotators / gamma Dor pulsators masquerading as >12-hr transits.
    # Binning raw_flux to 2-hr medians (with the transit window masked out) cuts 2-min white noise
    # by ~7.7x so low-amplitude (±400-1000 ppm) 2-7 day F-star waves cannot hide beneath photon noise,
    # while deep or sharp genuine transits (e.g. TOI-2180 b with depth/swing ~ 3.0, or HD 18646 with
    # dur < 12 hr and dur/P_LS ~ 0.05) pass cleanly.
    if len(time) >= 400:
        try:
            from astropy.timeseries import LombScargle

            raw_norm = raw_flux / np.nanmedian(raw_flux)
            oot_var_mask = np.isfinite(time) & np.isfinite(raw_norm) & (
                np.abs(time - t0_best) > max(0.75 * dur_best, 0.5)
            )
            t_oot_v = time[oot_var_mask]
            f_oot_v = raw_norm[oot_var_mask]
            if len(t_oot_v) >= 200 and (t_oot_v[-1] - t_oot_v[0]) > 4.0:
                bin_d = 2.0 / 24.0
                edges_v = np.arange(float(t_oot_v[0]), float(t_oot_v[-1]) + bin_d, bin_d)
                binned = _binned_medians(t_oot_v, f_oot_v, edges_v, min_points=5)
                valid = np.isfinite(binned)
                if np.sum(valid) >= 35:
                    bt_arr = (0.5 * (edges_v[:-1] + edges_v[1:]))[valid]
                    bf_arr = binned[valid]
                    oot_swing_90 = float(np.percentile(bf_arr, 95) - np.percentile(bf_arr, 5))
                    pos_peak_95 = float(np.percentile(bf_arr, 95) - np.median(bf_arr))
                    raw_in_m = np.isfinite(raw_norm) & (np.abs(time - t0_best) <= max(0.35 * dur_best, 0.08))
                    raw_dip = (
                        float(np.median(f_oot_v) - np.median(raw_norm[raw_in_m]))
                        if int(np.sum(raw_in_m)) >= 5
                        else 0.0
                    )
                    eff_depth = max(depth_best, raw_dip)
                    depth_to_swing = eff_depth / max(oot_swing_90, 1e-6)
                    raw_depth_to_swing = raw_dip / max(oot_swing_90, 1e-6)

                    ls = LombScargle(bt_arr, bf_arr - 1.0)
                    ls_freq, ls_pow = ls.autopower(minimum_frequency=1.0 / 12.0, maximum_frequency=1.0 / 0.5)
                    top_i = int(np.argmax(ls_pow))
                    ls_2hr_max = float(ls_pow[top_i])
                    p_ls_2hr = float(1.0 / ls_freq[top_i])
                    dur_to_period = float(dur_best / max(p_ls_2hr, 1e-6))

                    raw_std_ppm = float(np.nanstd(f_oot_v) * 1e6)
                    is_periodic_rotator = (
                        dur_best * 24.0 > 12.0
                        and (
                            (ls_2hr_max >= 0.18 and depth_to_swing < 1.35 and dur_to_period >= 0.12)
                            or (dur_best * 24.0 > 14.0 and raw_std_ppm > 1800.0 and ls_2hr_max > 0.40 and depth_to_swing < 1.50)
                        )
                    )
                    # Multi-mode SPB / gamma Dor pulsators split power across 3-5 modes (so single-mode
                    # LS power can sit at 0.10-0.18), but exhibit large symmetric upward peaks and raw dips
                    # smaller than their own OOT 5-95% swing (e.g., HD 31726, HD 51925: raw/swing ~ 0.50).
                    is_multimode_pulsator = (
                        dur_best * 24.0 > 12.0
                        and oot_swing_90 > 1200e-6
                        and raw_depth_to_swing < 0.85
                        and pos_peak_95 >= 0.55 * max(raw_dip, 1e-6)
                        and ls_2hr_max >= 0.10
                    )
                    # Fast, large-amplitude spotted M-dwarf rotators (P ~ 0.5-2 d, >0.8% peak-to-peak):
                    # Savitzky-Golay detrending leaves short 2-6 hr rotation troughs whose raw dip depth
                    # is strictly smaller than the star's own periodic rotation wave.
                    is_fast_spotted_mdwarf = (
                        oot_swing_90 > 8000e-6
                        and raw_depth_to_swing < 0.75
                        and ls_2hr_max >= 0.25
                        and dur_to_period >= 0.08
                    )
                    if is_periodic_rotator or is_multimode_pulsator or is_fast_spotted_mdwarf:
                        flags.append("STARSPOT_ROTATOR")
                        hard_reject = True
        except Exception:
            pass
    if asteroid_bkg_artifact:
        flags.append("ASTEROID_BKG_ARTIFACT")
        hard_reject = True
    if bkg_sigma is not None and bkg_sigma > 6.0:
        flags.append("BKG_SPIKE")
        hard_reject = True
    elif bkg_sigma is not None and bkg_sigma > 3.5:
        flags.append("BKG_ELEVATED")
    if momentum_dump_step_px is not None and momentum_dump_step_px > 0.008:
        flags.append("MOMENTUM_DUMP_JUMP")
        hard_reject = True
    if centroid_shift_sigma is not None and centroid_shift_px is not None:
        if centroid_shift_sigma > 5.0 and centroid_shift_px > 0.025:
            flags.append("CENTROID_SHIFT_EB")
            hard_reject = True
        elif centroid_shift_sigma > 3.5 and centroid_shift_px > 0.015:
            flags.append("MILD_CENTROID_SHIFT")
    if r_planet_rjup is not None and r_planet_rjup > 2.2:
        flags.append("TOO_LARGE_LIKELY_EB")
        hard_reject = True
    elif r_planet_rjup is not None and r_planet_rjup > 1.6:
        flags.append("LARGE_RADIUS_CHECK_EB")
    if flat_best < 0.12:
        flags.append("V_SHAPED")
    if n_dips_in_sector >= 3:
        flags.append("MULTI_DIP_PERIODIC")
    if contratio is not None and contratio > 0.25:
        flags.append("HIGH_CONTAMINATION")

    # Composite quality score for ranking
    score = (
        min(snr_red, 25.0) * 2.0
        + min(snr_white, 40.0) * 0.5
        + flat_best * 12.0
        - symmetry_diff * 15.0
        - baseline_step * 15.0
        - (10.0 if "V_SHAPED" in flags else 0.0)
        - (8.0 if "MULTI_DIP_PERIODIC" in flags else 0.0)
        - (15.0 if "LARGE_RADIUS_CHECK_EB" in flags else 0.0)
        - (30.0 if hard_reject else 0.0)
    )

    if hard_reject:
        tier = "REJECT"
    elif (
        snr_red >= 8.0
        and not sparse_core
        and not sparse_baseline
        and fit_warning is None
        and flat_best >= 0.15
        and n_dips_in_sector <= 2
        and "MILD_CENTROID_SHIFT" not in flags
        and "LARGE_RADIUS_CHECK_EB" not in flags
    ):
        tier = "PASS_A"
    else:
        tier = "PASS_B"

    return TransitCandidate(
        tic_id=int(tic_id),
        sector=int(sector),
        t0_btjd=t0_best,
        depth=depth_best,
        depth_ppm=depth_best * 1e6,
        duration_hr=dur_best * 24.0,
        flat_ratio=flat_best,
        snr_red=snr_red,
        snr_white=snr_white,
        delta_chi2=delta_chi2,
        n_in_transit=n_in,
        n_dips_in_sector=n_dips_in_sector,
        symmetry_diff=symmetry_diff,
        baseline_step=baseline_step,
        sap_depth_ratio=sap_depth_ratio,
        bkg_sigma=bkg_sigma,
        centroid_shift_px=centroid_shift_px,
        centroid_shift_sigma=centroid_shift_sigma,
        near_gap=near_gap,
        core_coverage=core_coverage,
        left_coverage=left_coverage,
        right_coverage=right_coverage,
        lc_scatter_ppm=lc_scatter_ppm,
        tmag=tmag,
        teff_k=teff_k,
        r_star_rsun=r_star,
        m_star_msun=m_star,
        contratio=contratio,
        r_planet_rearth=r_planet_rearth,
        r_planet_rjup=r_planet_rjup,
        est_period_days=est_period_days,
        tier=tier,
        flags=flags,
        score=float(score),
    )


def _safe_float(v: Any) -> float | None:
    if v is None:
        return None
    try:
        fv = float(v)
        return fv if np.isfinite(fv) else None
    except (TypeError, ValueError):
        return None
