"""Offline checks of trial periods against cached TESS SPOC light curves."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import math

from astropy.io import fits
import numpy as np

from .detector import trapezoid_model


@dataclass
class Sector:
    number: int
    cadence: float  # days
    time: np.ndarray
    ppm: np.ndarray


def load_sectors(folder: Path, tic: int) -> list[Sector]:
    sectors = {}
    for path in sorted(folder.glob(f"*-{tic:016d}-*_lc.fits")):
        with fits.open(path, memmap=False) as hdus:
            primary, h = hdus[0].header, hdus[1].header
            if primary["TICID"] != tic or h.get("TICID", tic) != tic:
                raise ValueError(f"Unexpected TIC in {path.name}")
            if h["BJDREFI"] != 2457000 or h.get("BJDREFF", 0) != 0 or h["TIMESYS"] != "TDB":
                raise ValueError(f"Expected BTJD in {path.name}")
            number, cadence = int(primary["SECTOR"]), float(h["TIMEDEL"])
            if not math.isfinite(cadence) or cadence <= 0:
                raise ValueError(f"Invalid TIMEDEL in {path.name}")
            if number in sectors:
                raise ValueError(f"Duplicate S{number}. Select one light curve per sector.")
            d = hdus[1].data
            t, f = d["TIME"].astype(float), d["PDCSAP_FLUX"].astype(float)
            keep = (d["QUALITY"] == 0) & np.isfinite(t) & np.isfinite(f) & (f > 0)
            t, f = t[keep], f[keep]
            if not len(t) or np.any(np.diff(t) <= 0):
                raise ValueError(f"No valid or strictly increasing samples in {path.name}")
            sectors[number] = Sector(number, cadence, t, (f / np.median(f) - 1) * 1e6)
    if not sectors:
        raise ValueError(f"No cached SPOC *_lc.fits for TIC {tic} in {folder}")
    return list(sectors.values())


def trials(events, duration_hr, min_period, max_period=None, opposite=False):
    """Generate (orbital period, event spacing, known indices) from BTJD anchors."""
    times = np.sort(np.asarray(events, dtype=float))
    if len(times) < 2 or not np.all(np.isfinite(times)) or np.any(np.diff(times) <= 0):
        raise ValueError("Supply at least two distinct, finite event times in BTJD")
    if opposite and len(times) != 2:
        raise ValueError("--opposite requires exactly two events")
    if not all(math.isfinite(x) and x > 0 for x in (duration_hr, min_period)):
        raise ValueError("Duration and minimum period must be finite and positive")
    if max_period is not None and (not math.isfinite(max_period) or max_period < min_period):
        raise ValueError("Maximum period must be finite and >= minimum period")
    factor = 2 if opposite else 1
    # The fits assume isolated events. Keep adjacent dips out of the shoulders.
    if min_period / factor <= 2.1 * duration_hr / 24:
        raise ValueError("Increase minimum period so adjacent events cannot overlap the baseline")
    span = times[-1] - times[0]
    for n in range(1, math.floor(factor * span / min_period + 1e-9) + 1, factor):
        period = factor * span / n
        if max_period is not None and period > max_period + 1e-9:
            continue
        spacing = span / n
        indices = np.rint((times - times[0]) / spacing).astype(int)
        residual = times - times[0] - indices * spacing
        if np.all(np.diff(indices) > 0) and np.max(np.abs(residual)) <= 0.1 * duration_hr / 24:
            yield period, spacing, set(indices.tolist())


def measure_window(sector: Sector, mid: float, duration_hr: float) -> dict:
    """Scale the HD 18646 reference windows with duration. Missing depth stays null."""
    scale = duration_hr / 10.4
    offsets = np.array([-16, -6, -3, 3, 6, 16]) * scale / 24
    a, b, c, d, e, f = np.searchsorted(sector.time, mid + offsets)
    core, before, after = int(d - c), int(b - a), int(f - e)
    record = dict(sector=sector.number, btjd=mid, core=core, before=before, after=after,
                  status="insufficient", depth_ppm=None)
    per_hour = scale / (24 * sector.cadence)
    if core < max(4, math.ceil(4.5 * per_hour - 1e-6)) or min(before, after) < max(
        5, math.ceil(6 * per_hour - 1e-6)
    ):
        return record
    x = (sector.time[a:f] - mid) * 24 / scale
    loss = trapezoid_model(x, 0, 1, 10.4, .38, 0)
    design = np.column_stack([np.ones_like(x), x / 16, (x / 16) ** 2, loss])
    params, _, rank, _ = np.linalg.lstsq(design, sector.ppm[a:f], rcond=None)
    if rank == 4:
        record.update(status="measured", depth_ppm=float(params[-1]))
    return record


def scan(sectors, events, duration_hr, min_period, max_period=None, opposite=False):
    """Check additional predicted centres within each sector, excluding supplied anchors."""
    rows = []
    for period, spacing, known in trials(events, duration_hr, min_period, max_period, opposite):
        epoch = min(events)
        windows = []
        for sector in sectors:
            first = math.ceil((sector.time[0] - epoch) / spacing)
            last = math.floor((sector.time[-1] - epoch) / spacing)
            for i in range(first, last + 1):
                if i not in known:
                    measurement = measure_window(sector, epoch + i * spacing, duration_hr)
                    windows.append(dict(index=i, **measurement))
        depths = [w["depth_ppm"] for w in windows if w["depth_ppm"] is not None]
        rows.append(dict(period_days=period, intervals=max(known), measured=len(depths),
                         insufficient=len(windows) - len(depths),
                         largest_depth_ppm=max(depths, default=None), windows=windows))
    return rows
