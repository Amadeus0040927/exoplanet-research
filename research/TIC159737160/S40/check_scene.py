"""Validate saved S40 results and plot the model and injection comparisons."""
import argparse
import os
from pathlib import Path

import numpy as np

from scene import HERE, REGION, X, Y, fit, load, profile, read, templates, transit


def direct_test(root, injections, depths):
    """Re-fit actual modified pixel arrays, independently of the response matrix."""
    u, images, shifts, controls, offsets, duration, pred = load(root)
    prof = profile(images, u)
    common = np.nanmedian(controls, axis=0)
    plane = np.column_stack([np.ones(REGION.sum()), X[REGION]-9, Y[REGION]-9])
    for day in [0] + [round(row[0] - pred) for row in injections]:
        t = u - 24 * day
        mask = abs(t) < 12
        if not day:
            mask |= abs(t) < 16
        pixels = images[mask][:, REGION]
        psf = templates(prof, shifts[mask], offsets[:9], "empirical")
        A = np.concatenate([psf, np.broadcast_to(plane, (len(psf), *plane.shape))], axis=2)

        def solve(cube):
            return np.array([np.linalg.lstsq(a, y, rcond=None)[0][[0, 3]]
                             for a, y in zip(A, cube)])

        def measure(f):
            return fit(t[mask], shifts[mask], f / common[mask, None] * 1e6 / norm,
                       duration, "step")

        f = solve(pixels)
        if not day:
            norm = np.median(f[(abs(t[mask]) > 3) & (abs(t[mask]) < 16), 0])
            np.testing.assert_allclose(measure(f), depths[0], atol=0.006, rtol=0)
            continue
        injected = templates(prof, shifts[mask], offsets[[0, 3]], "gaussian")
        amplitude = 0.0025 * norm * common[mask] * transit(t[mask], duration)
        values = [*measure(f)]
        for j in (0, 1):
            altered = pixels - amplitude[:, None] * injected[:, :, j]
            values.extend(measure(solve(altered)))
        row, = injections[abs(injections[:, 0] - pred - day) < 1e-5]
        np.testing.assert_allclose(values, row[1:], atol=0.006, rtol=0)


def plot(inj, depths):
    os.environ.setdefault("MPLCONFIGDIR", str(HERE.parent / ".mpl"))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import StrMethodFormatter

    blue, orange, ink = "#086688", "#b4451a", "#183449"
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.6, 5.1))
    fig.subplots_adjust(left=.15, right=.97, top=.76, bottom=.21, wspace=.40)
    fig.text(.035, .91, "TIC 159737160   /   Sector 40", fontsize=19, color=ink, weight="bold")
    fig.text(.035, .843, "Flux loss in ppm of the fitted target baseline. Negative values indicate brightening.",
             fontsize=10.5, color=ink)
    for ax, title in [(a, "Source assignment"), (b, "25 other observing windows")]:
        ax.set_title(title, loc="left", pad=10, fontsize=12, color=ink, weight="bold")
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors=ink, labelsize=9)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#dae2e7", linewidth=.8)
        ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    a.axvline(0, color="#8ca0af")
    for j, color, name in [(0, blue, "Target"), (1, orange, "Nearest star")]:
        a.errorbar(depths[:, j], np.arange(3) + (j-.5)*.22, xerr=depths[:, j+2],
                   fmt="o", color=color, capsize=3, label=name)
    a.set_yticks(range(3), ["Empirical, 9 stars", "Gaussian, 9 stars", "Empirical, 11 stars"])
    a.set_ylim(2.95, -.5)
    a.legend(frameon=False, ncol=2, loc="lower center", fontsize=9)
    a.set_xlabel("Depth ± block resampling SD (ppm)", color=ink)
    b.grid(axis="y", color="#dae2e7", linewidth=.8)
    b.plot([-1400, 3900], [-1400, 3900], "--", color="#9fb0ba", lw=1)
    for i, color, name in [(1, "#82919a", "Original"), (3, blue, "Target dip"), (5, orange, "Neighbor dip")]:
        b.scatter(inj[:, i], inj[:, i+1], s=20, alpha=.8, color=color, label=name)
    b.scatter(*depths[0, :2], marker="*", s=175, color=ink, label="S40 event")
    b.set(xlim=(-1450, 4150), ylim=(-1150, 4000), xlabel="Target (ppm)", ylabel="Nearest star (ppm)")
    b.legend(frameon=True, facecolor="white", edgecolor="white", framealpha=1, fontsize=8, loc="upper right")
    fig.text(.035, .045, "Left: fixed 4.69 h template with step correction.    Right: 2,500 ppm simulated dips, empirical 9-star extraction.",
             fontsize=9, color=ink)
    fig.savefig(HERE / "scene.png", dpi=160)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parent)
    args = parser.parse_args()
    rows = read(HERE / "scene_depths.csv")
    assert len(rows) == 21
    values = np.array([[float(r[k]) for k in ("target_ppm", "neighbor_ppm", "target_se", "neighbor_se")]
                       for r in rows if (r["baseline"], r["controls"], r["shape"]) == ("step", "all", "short")])
    trials = np.loadtxt(HERE / "scene_injections.csv", delimiter=",", skiprows=1)
    assert trials.shape == (25, 7) and np.all(np.diff(trials[:, 0]) >= 1)
    direct_test(args.root, trials, values[:, :2])
    print("Correct larger component:", sum(trials[:, 3] > trials[:, 4]), sum(trials[:, 6] > trials[:, 5]))
    print("Smallest margins:", min(trials[:, 3]-trials[:, 4]), min(trials[:, 6]-trials[:, 5]))
    plot(trials, values)
