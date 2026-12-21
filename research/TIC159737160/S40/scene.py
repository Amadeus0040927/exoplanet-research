"""S40 simultaneous scene photometry and source-swap injection checks."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
import zipfile

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
ZIP_HASH = "cf4cecdfc02ffdd86e7d01aec1f50d30b092a2fdfdbe232302e8138079cef826"
GAIA_HASH = "57d3ab29e3a8f23cf83ec2d3c74f9a7718cd62f87baf9a53eab714e2f77575d9"
Y, X = np.indices((17, 17))
REGION = (abs(X - 9) <= 4) & (abs(Y - 9) <= 4)


def read(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(name, columns, rows):
    with (HERE / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(columns.split(","))
        writer.writerows(rows)


def verify(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Input differs from original: {path}")


def load(root):
    data = root / "data"
    path = root / "S40/tesscut.zip"
    verify(path, ZIP_HASH)
    with zipfile.ZipFile(path) as z:
        name, = z.namelist()
        with fits.open(io.BytesIO(z.read(name))) as h:
            cut = h[1].data.copy()
            wcs = WCS(h[2].header)
    verify(data / "gaia.csv", GAIA_HASH)
    stars = read(data / "gaia.csv")
    xy = wcs.all_world2pix(np.array([[float(r["ra"]), float(r["dec"])] for r in stars]), 0)
    offsets = xy - xy[0]
    sep = np.linalg.norm(offsets, axis=1)
    assert np.argmin(sep[1:]) + 1 == 3
    extended = [i for i, r in enumerate(stars) if float(r["phot_g_mean_mag"]) < 18 or sep[i] < 2.1]
    assert extended == [*range(9), 17, 25]
    save("scene_sources.csv", "index,gaia_dr3,G,dx_px,dy_px,separation_px",
         [[i, stars[i]["source_id"], stars[i]["phot_g_mean_mag"],
           *offsets[i].round(5), round(sep[i], 5)] for i in extended])

    manifest = read(HERE.parent / "manifest.csv")
    files = [r for r in manifest if "s0040" in r["filename"] and "tess-spoc" in r["filename"]]
    curves = []
    for r in files:
        path = data / r["filename"]
        verify(path, r["sha256"])
        table = fits.getdata(path, 1)
        if path.name.endswith("tp.fits"):
            pix = table
        elif path.parent == data:
            lc = table
        else:
            curves.append((path.name, table))
    assert len(curves) == 12
    sc = pix["TIME"] - pix["TIMECORR"]
    ct = cut["TIME"] - cut["TIMECORR"]
    valid = np.flatnonzero(np.isfinite(sc))
    ix = valid[np.searchsorted(sc[valid], ct - 1e-6)]
    assert len(np.unique(ix)) == len(ct) == 3927 and np.max(abs(sc[ix] - ct)) < 1e-7
    assert np.array_equal(pix["CADENCENO"], lc["CADENCENO"])
    events = {int(r["sector"]): r for r in read(HERE.parent / "events.csv") if r["series"] == "PDCSAP"}
    a, b = (float(events[s]["btjd"]) for s in [52, 80])
    duration = np.mean([float(events[s]["T14_hr"]) for s in [52, 80]])
    pred = a - 3 * (b - a) / 7
    u = (pix["TIME"][ix] - pred) * 24
    shifts = np.column_stack([pix[k][ix] for k in ("POS_CORR1", "POS_CORR2")]).astype(float)
    images = cut["FLUX"].astype(float)
    ok = (pix["QUALITY"][ix] | cut["QUALITY"] | lc["QUALITY"][ix]) == 0
    ok &= np.isfinite(shifts).all(axis=1) & np.isfinite(images).all(axis=(1, 2))
    ok &= np.isfinite(lc["SAP_FLUX"][ix] + lc["PDCSAP_FLUX"][ix])
    controls = []
    for _, d in sorted(curves):
        assert np.array_equal(pix["CADENCENO"], d["CADENCENO"])
        v = d["SAP_FLUX"][ix].astype(float)
        v[d["QUALITY"][ix] != 0] = np.nan
        controls.append(v / np.nanmedian(v[ok & (abs(u) > 3) & (abs(u) < 16)]))
    ok &= np.isfinite(controls).sum(axis=0) >= 9
    assert (ok & (abs(u) < duration / 2)).sum() == 28
    shifts -= np.median(shifts[ok & (abs(u) > 6)], axis=0)
    return u[ok], images[ok], shifts[ok], np.array(controls)[:, ok], offsets, duration, pred


def profile(images, u):
    off = images[abs(u) > 6]
    ref = np.median(off - np.median(off, axis=(1, 2))[:, None, None], axis=0)
    core = np.hypot(X - 8.54, Y - 8.87) < 2.55

    def residual(p):
        x, y, amp, sky, sigma = p
        model = sky + amp * np.exp(-0.5 * ((X - x)**2 + (Y - y)**2) / sigma**2)
        return (model - ref)[core]

    x, y, _, sky, sigma = least_squares(residual, [8.54, 8.87, 1000, 0, 0.8]).x
    empirical = np.maximum(ref - sky, 0) * np.clip(2.6 - np.hypot(X - x, Y - y), 0, 1)
    print("Profile center, Gaussian sigma", x, y, sigma)
    return x, y, sigma, empirical / empirical.sum()


def templates(profile_data, shifts, offsets, kind):
    """Translate a shared profile. Keep edge losses for stars near the stamp boundary."""
    x, y, sigma, empirical = profile_data
    delta = offsets[None, :, :] + shifts[:, None, :]
    dx = X[REGION] - delta[:, :, 0, None]
    dy = Y[REGION] - delta[:, :, 1, None]
    if kind == "empirical":
        # Bilinear shifts preserve summed flux before the stamp boundary.
        img = map_coordinates(empirical, [dy, dx], order=1)
    else:
        img = np.exp(-0.5 * ((dx-x)**2 + (dy-y)**2) / sigma**2) / (2*np.pi*sigma**2)
    return img.transpose(0, 2, 1)


def extract(images, prof, shifts, offsets, kind, ids, sky_plane=True):
    plane = np.column_stack([np.ones(REGION.sum()), X[REGION]-9, Y[REGION]-9])
    if not sky_plane:
        plane = plane[:, :1]
    flux, response = [], []
    for start in range(0, len(shifts), 128):
        sl = slice(start, start + 128)
        psf = templates(prof, shifts[sl], offsets[ids], kind)
        matrix = np.concatenate([psf, np.broadcast_to(plane, (len(psf), *plane.shape))], axis=2)
        assert np.max(np.linalg.cond(matrix)) < 1e4
        inv = np.linalg.pinv(matrix)[:, [0, 3], :]
        flux.append((inv @ images[sl][:, REGION, None])[:, :, 0])
        # Linear extraction of a Gaussian injection through the same inverse.
        response.append(inv @ templates(prof, shifts[sl], offsets[[0, 3]], "gaussian"))
    return np.vstack(flux), np.vstack(response)


def transit(u, duration, ramp=0.5):
    sub = np.arange(-7, 8) / 90
    return np.clip((duration / 2 - abs(u[:, None] + sub)) / ramp, 0, 1).mean(axis=1)


def fit(u, shifts, flux, duration, mode, bootstrap=False, ramp=0.5):
    mask = (abs(u) < 12) & (u < (3.5 if mode == "pre" else 12))
    t = u[mask]
    cols = [np.ones_like(t), t/12, (t/12)**2, *shifts[mask].T]
    if mode == "step":
        cols.append(t > 3.8)
    design = np.column_stack([*cols, -transit(t, duration, ramp)])
    inv = np.linalg.pinv(design)
    y = flux[mask]
    coeff = inv @ y
    depth = coeff[-1]
    if not bootstrap:
        return depth
    # Same sign per hour and for both stars preserves within-block correlation.
    rng = np.random.default_rng(159737160)
    _, group = np.unique(np.floor(t), return_inverse=True)
    signs = rng.choice([-1, 1], size=(5000, group.max()+1))
    samples = depth + signs[:, group] @ (inv[-1, :, None] * (y - design @ coeff))
    diff = samples[:, 0] - samples[:, 1]
    return np.r_[depth, samples.std(axis=0), np.percentile(diff, [2.5, 97.5])]

def main(root):
    u, images, shifts, controls, offsets, duration, pred = load(root)
    prof = profile(images, u)
    models = [("empirical", list(range(9))), ("gaussian", list(range(9))),
              ("empirical", [*range(9), 17, 25])]
    out, tests = [], []
    for kind, ids in models:
        flux, response = extract(images, prof, shifts, offsets, kind, ids)
        norm = np.median(flux[(abs(u) > 3) & (abs(u) < 16), 0])
        assert norm > 0
        common = np.nanmedian(controls, axis=0)
        corrected = flux / common[:, None] * 1e6 / norm
        for mode in ("step", "no_step", "pre"):
            values = fit(u, shifts, corrected, duration, mode, bootstrap=True)
            out.append([kind, len(ids), mode, "all", "short", *values.round(2)])
        values = fit(u, shifts, corrected, 5.715, "step", bootstrap=True, ramp=1.5)
        out.append([kind, len(ids), "step", "all", "long", *values.round(2)])
        for label, scale in [("even", np.nanmedian(controls[::2], axis=0)),
                             ("odd", np.nanmedian(controls[1::2], axis=0)),
                             ("none", np.ones_like(common))]:
            values = fit(u, shifts, flux / scale[:, None] * 1e6 / norm,
                         duration, "step", bootstrap=True)
            out.append([kind, len(ids), "step", label, "short", *values.round(2)])
        for name in ("moving_plane", "fixed_plane", "moving_constant"):
            if name == "moving_plane":
                test = flux
            else:
                pos = np.zeros_like(shifts) if name == "fixed_plane" else shifts
                test, _ = extract(images, prof, pos, offsets, kind, ids,
                                  sky_plane=name != "moving_constant")
            level = np.median(test[(abs(u) > 3) & (abs(u) < 16)], axis=0)
            value = fit(u, shifts, test / common[:, None] * 1e6 / level[0], duration, "step")
            tests.append([kind, len(ids), name, *level.round(3), *value.round(2)])
        if kind == "empirical" and len(ids) == 9:
            injections(u, shifts, corrected, response, duration, pred)
    save("scene_models.csv", "profile,n_stars,geometry,target_e_s,neighbor_e_s,target_ppm,neighbor_ppm", tests)
    save("scene_depths.csv", "profile,n_stars,baseline,controls,shape,target_ppm,neighbor_ppm,"
         "target_se,neighbor_se,difference_p025,difference_p975", out)


def injections(u, shifts, corrected, response, duration, pred):
    # Separate 24 h windows on either side. Inject a different spatial profile.
    rows = []
    for day in range(int(np.floor(u.min()/24)), int(np.ceil(u.max()/24))+1):
        t = u - 24 * day
        if day == 0 or (abs(t) < duration/2).sum() < 24:
            continue
        if min(((t*s > 3) & (t*s < 12)).sum() for s in (-1, 1)) < 36:
            continue
        loss = 2500 * transit(t, duration)
        base = fit(t, shifts, corrected, duration, "step")
        recovery = []
        for j in range(2):
            injected = corrected - loss[:, None] * response[:, :, j]
            recovery.extend(fit(t, shifts, injected, duration, "step"))
        rows.append([round(pred + day, 7), *np.round(base, 2), *np.round(recovery, 2)])
    save("scene_injections.csv", "btjd,blank_target,blank_neighbor,inject_target_at_target,"
         "inject_target_at_neighbor,inject_neighbor_at_target,inject_neighbor_at_neighbor", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parent)
    main(parser.parse_args().root)
