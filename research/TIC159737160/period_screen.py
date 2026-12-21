"""Screen fixed periods >= 1 day without using Sector 40 photometry."""
import argparse
import csv
import hashlib
from pathlib import Path

import numpy as np
from astropy.io import fits

ROOT = Path(__file__).resolve().parent
EDGES = np.array([-8, -3, -2, 2, 3, 8]) / 24
LIMIT = 1400  # ppm, descriptive threshold only


def rows(name):
    with (ROOT / name).open(newline="") as f:
        return list(csv.DictReader(f))


def load(data):
    hashes = {r["filename"]: r["sha256"] for r in rows("manifest.csv")}
    curves = {}
    for r in rows("coverage.csv"):
        s = int(r["sector"])
        if s == 40:
            continue
        name = f"hlsp_tess-spoc_tess_phot_0000000159737160-s{s:04d}_tess_v1_lc.fits"
        path = data / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[name]:
            raise ValueError(f"Unexpected file: {path}")
        d = fits.getdata(path, 1)
        t, y = d["TIME"].astype(float), d["PDCSAP_FLUX"].astype(float)
        ok = np.isfinite(t + y) & (d["QUALITY"] == 0)
        assert ok.sum() == int(r["good_pdcsap"]) and np.all(np.diff(t[ok]) > 0)
        curves[s] = t[ok], y[ok], float(r["cadence_s"]) / 3600
    return curves


def boxes(t, y, centers):
    # Interpolate the two sideband means to the mean in-box time.
    idx = np.searchsorted(t, centers[:, None] + EDGES).T
    a, b = idx[::2], idx[1::2]
    count = b - a

    def means(values):
        sums = np.r_[0., np.cumsum(values)]
        return (sums[b] - sums[a]) / np.maximum(count, 1)

    left, mid, right = means(t - t[0])
    low, flux, high = means(y)
    with np.errstate(divide="ignore", invalid="ignore"):
        base = low + (high - low) * (mid - left) / (right - left)
        return count, 1e6 * (1 - flux / base)


def envelope(curve, center, width):
    t, y, hours = curve
    lo, hi = center - width, center + width
    if lo + EDGES[0] < t[0] or hi + EDGES[-1] > t[-1]:
        return None
    i, j = np.searchsorted(t, [lo + EDGES[0], hi + EDGES[-1]])
    if i == j:
        return None
    t, y = t[i:j], y[i:j]
    # A half-open box changes membership only as an edge crosses a cadence.
    cross = t[:, None] - EDGES
    cuts = np.unique(np.r_[lo, cross[(cross > lo) & (cross < hi)], hi])
    trials = np.r_[lo, center, hi, (cuts[:-1] + cuts[1:]) / 2]
    count, depth = boxes(t, y, trials)
    if np.any(count.min(axis=1) * hours < [3.5, 3., 3.5]):
        return None
    assert np.isfinite(depth).all()
    return [round(float(x), 2) for x in (depth[1], depth.min(), depth.max())]


def first_window(curves, k, period, epoch, e52, e80):
    # Earliest fully covered additional event, chosen without looking at depth.
    for sector, curve in sorted(curves.items()):
        t = curve[0]
        for n in range(int(np.ceil((t[0]-epoch)/period)), int(np.floor((t[-1]-epoch)/period))+1):
            if n in (-k, 0):
                continue
            c = epoch + n * period
            width = 3 * (abs(n/k) * e52 + abs(1+n/k) * e80)
            depth = envelope(curve, c, width)
            if depth is not None:
                return [sector, n, round(c, 7), round(width * 1440, 3), *depth,
                        "shallow" if depth[-1] < LIMIT else "review"]
    return [""] * 7 + ["uncovered"]


def main(data):
    curves = load(data)
    events = {int(r["sector"]): (float(r["btjd"]), float(r["btjd_error_d"]))
              for r in rows("events.csv") if r["series"] == "PDCSAP"}
    t52, e52 = events[52]
    t80, e80 = events[80]
    gap = t80 - t52
    for s, c in [(52, t52), (80, t80)]:
        result = envelope(curves[s], c, 3 * events[s][1])
        print("Control", s, result)
        assert result and result[1] > LIMIT
    results = []
    for k in range(1, int(gap) + 1):
        p = gap / k
        window = first_window(curves, k, p, t80, e52, e80)
        delta = events[40][0] - t80
        residual = (delta - round(delta / p) * p) * 1440
        results.append([k, round(p, 9), round(residual, 3), *window])
    with (ROOT / "period_screen.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow("cycles,period_d,S40_residual_min,sector,n_from_S80,btjd,half_width_min,nominal_ppm,min_ppm,max_ppm,status".split(","))
        writer.writerows(results)
    for status in ("uncovered", "review", "shallow"):
        group = [r for r in results if r[-1] == status]
        print(status, len(group), [r[0] for r in group[:12]])
    print("Largest upper depth", max((r for r in results if r[3]), key=lambda r: r[-2]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    main(parser.parse_args().data)
