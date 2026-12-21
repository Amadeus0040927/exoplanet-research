"""Check the saved screen against direct masks and simple injected dips."""
import numpy as np

from period_screen import LIMIT, load, rows


def check(data):
    curves = load(data)
    results = rows("period_screen.csv")
    assert [int(r["cycles"]) for r in results] == list(range(1, 770))
    assert [int(r["cycles"]) for r in results if r["status"] == "uncovered"] == list(range(1, 10))
    recovered = []
    for r in results[9:]:
        assert r["status"] == "shallow"
        time, flux, hours = curves[int(r["sector"])]
        center = float(r["btjd"])
        use = abs(time - center) < 0.4
        for offset in (-0.99, 0, 0.99):
            x = (time[use] - center - offset * float(r["half_width_min"]) / 1440) * 24
            left = (x >= -8) & (x < -3)
            mid = (x >= -2) & (x < 2)
            right = (x >= 3) & (x < 8)
            assert min(left.sum(), right.sum()) * hours >= 3.5 and mid.sum() * hours >= 3
            y = flux[use]
            base = np.interp(x[mid].mean(), [x[left].mean(), x[right].mean()],
                             [y[left].mean(), y[right].mean()])
            depth = 1e6 * (1 - y[mid].mean() / base)
            assert float(r["min_ppm"]) - 0.01 <= depth <= float(r["max_ppm"]) + 0.01
            if offset == 0:
                assert abs(depth - float(r["nominal_ppm"])) < 0.01
            # Average over 31 equally spaced exposure subintervals.
            z = x[mid, None] + hours * np.arange(-15, 16) / 31
            shape = np.clip((2.35 - abs(z)) / 0.4, 0, 1).mean(axis=1)
            injected = y[mid] * (1 - 0.0028 * shape)
            recovered.append(1e6 * (1 - injected.mean() / base))
    print(len(recovered), "checks, minimum injected depth (ppm)", min(recovered))
    assert min(recovered) > LIMIT


if __name__ == "__main__":
    from pathlib import Path
    import sys
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data")
