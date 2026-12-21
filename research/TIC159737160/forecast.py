"""Conditional transit predictions based on the S52 and S80 times.

Uses geocentric UTC and a separately labelled timing envelope. All periods
are conditional on a constant ephemeris and the assigned cycle count.
"""
import csv
from datetime import timedelta, timezone
from pathlib import Path

import numpy as np
import astropy.units as u
from astropy.coordinates import AltAz, EarthLocation, SkyCoord, get_sun
from astropy.time import Time, TimeDelta
from astropy.utils import iers

ROOT = Path(__file__).resolve().parent
TARGET = SkyCoord(268.104987 * u.deg, 37.572785 * u.deg, frame="icrs")
GEOCENTER = EarthLocation.from_geocentric(0, 0, 0, unit=u.m)
JST = timezone(timedelta(hours=9))
AS_OF = Time("2026-12-21T05:45:00", scale="utc")
END = Time("2028-06-15", scale="utc")
iers.conf.auto_download = False
iers.conf.auto_max_age = None
SITES = {"Tokyo_example": (35.68, 139.76), "Arizona_example": (32.0, -111.0),
         "Canary_example": (28.3, -16.5), "Hawaii_example": (19.8, -155.5)}


def read(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, fields, rows):
    with (ROOT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def to_utc(btjd):
    bjd = Time(2457000, btjd, format="jd", scale="tdb", location=GEOCENTER)
    obs = bjd
    for _ in range(4):
        obs = bjd - obs.light_travel_time(TARGET, kind="barycentric")
    assert abs((obs.tdb + obs.light_travel_time(TARGET) - bjd).sec) < 0.001
    return obs.utc


def fmt(t, zone=timezone.utc):
    dt = t.to_datetime(timezone=zone)
    return (dt + timedelta(seconds=30)).replace(second=0, microsecond=0).isoformat(timespec="minutes")


def visibility(center, half_h, duration, cycle):
    # 5-min sample spacing across the nominal transit and planning window.
    offsets = np.linspace(-half_h, half_h, int(np.ceil(2 * half_h * 12)) + 1)
    times = center + TimeDelta(offsets * 3600, format="sec")
    nominal = abs(offsets) <= duration / 2
    data = []
    for name, (lat, lon) in SITES.items():
        loc = EarthLocation.from_geodetic(lon * u.deg, lat * u.deg, 0 * u.m)
        frame = AltAz(obstime=times, location=loc, pressure=0 * u.hPa)
        altitude = TARGET.transform_to(frame).alt.deg
        sun = get_sun(times).transform_to(frame).alt.deg
        visible = (altitude >= 30) & (sun <= -12)
        data.append(dict(cycle=cycle, site=name, lat_deg=lat, lon_deg=lon,
                         nominal_samples=int(nominal.sum()),
                         nominal_good=int(np.sum(visible & nominal)),
                         whole_window_good=bool(np.all(visible))))
    return data


def main():
    events = read("events.csv")
    pdcsap = {int(r["sector"]): r for r in events if r["series"] == "PDCSAP"}
    t52, t80 = (float(pdcsap[s]["btjd"]) for s in (52, 80))
    e52, e80 = (float(pdcsap[s]["btjd_error_d"]) for s in (52, 80))
    duration = np.mean([float(pdcsap[s]["T14_hr"]) for s in (52, 80)])
    offset52, offset80 = (max(abs(float(r["btjd"]) - t)
                               for r in events if int(r["sector"]) == s)
                          for s, t in [(52, t52), (80, t80)])
    gap = t80 - t52
    all_rows = []
    vis = []
    alias_rows = []
    pointing = [r for r in read("forecast_tess_pointing.csv") if r["sector_start_utc_date"]]
    for k in range(1, 10):
        period = gap / k
        cycle = 1
        while True:
            weight = cycle / k
            btjd = t80 + cycle * period
            center = to_utc(btjd)
            if center > END:
                break
            day = center.isot[:10]
            sector = next((r["sector"] for r in pointing
                           if r["sector_start_utc_date"] <= day < r["sector_stop_utc_date"]), "")
            formal = np.hypot(weight * e52, (1 + weight) * e80) * 1440
            envelope = (weight * (3*e52 + offset52) +
                        (1+weight) * (3*e80 + offset80)) * 1440
            if k == 7:
                # 6.4 h assumed maximum duration plus one hour of baseline per side.
                half_h = 3.2 + 1 + envelope / 60
                row = dict(cycle=cycle, period_d=f"{period:.9f}", center_btjd=f"{btjd:.7f}",
                           center_utc=fmt(center), center_jst=fmt(center, JST),
                           formal_min=f"{formal:.1f}", timing_envelope_min=f"{envelope:.1f}",
                           plan_start_utc=fmt(center-TimeDelta(half_h*3600, format="sec")),
                           plan_end_utc=fmt(center+TimeDelta(half_h*3600, format="sec")),
                           plan_start_jst=fmt(center-TimeDelta(half_h*3600, format="sec"), JST),
                           plan_end_jst=fmt(center+TimeDelta(half_h*3600, format="sec"), JST),
                           planned_tess_footprint_sector=sector,
                           status="future" if center > AS_OF else "past")
                all_rows.append(row)
                if center > AS_OF:
                    vis.extend(visibility(center, half_h, duration, cycle))
            if center > AS_OF:
                alias_rows.append(dict(cycles_between_S52_S80=k, cycle_since_S80=cycle,
                                       period_d=f"{period:.9f}", center_btjd=f"{btjd:.7f}",
                                       center_utc=fmt(center), center_jst=fmt(center, JST),
                                       timing_envelope_min=f"{envelope:.1f}",
                                       planned_tess_footprint_sector=sector))
            cycle += 1
    assert len(all_rows) == 13 and sum(r["status"] == "future" for r in all_rows) == 5
    write("forecast.csv", list(all_rows[0]), all_rows)
    write("forecast_visibility.csv", list(vis[0]), vis)
    alias_rows.sort(key=lambda r: r["center_utc"])
    write("forecast_aliases.csv", list(alias_rows[0]), alias_rows)
    for r in all_rows[-5:]:
        print(r["cycle"], r["center_jst"], r["formal_min"], r["timing_envelope_min"],
              r["plan_start_jst"], r["plan_end_jst"])


if __name__ == "__main__":
    main()
