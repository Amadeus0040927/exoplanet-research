# Exoplanet Research — NASA TESS Single-Transit Pipeline

Automated Python pipeline for researching and discovering **long-period (single-transit) exoplanet candidates** in NASA TESS public SPOC 2-minute light curves.

## Strategy

NASA's automated transit-search pipelines generally require ≥ 2 periodic transits within a single ~27-day observing sector, leaving long-period (potentially habitable-zone) **single-transit** planets largely unexplored. This toolkit:

1. **Cross-matches & excludes known targets** using live NASA Exoplanet Archive (Confirmed Planets + TOIs) and ExoFOP-TESS (Community TOIs).
2. **Two-stage transit-preserving detrending** (wide 3.5-day masked rolling median + finer out-of-transit Savitzky-Golay smoothing) that removes stellar variability while preserving single transits up to ~24 hours long.
3. **Multi-duration matched-filter search** (1.5–24 hr) scored by empirical **red-noise SNR** ($\text{SNR}_{\text{red}}$) and full 2-minute trapezoid fitting.
4. **Automated false-positive vetting**:
   - Raw `SAP_FLUX` vs `PDCSAP_FLUX` consistency check
   - `SAP_BKG` background spike check (linearly detrended)
   - `MOM_CENTR1/2` centroid shift & spacecraft momentum-dump step-jump rejection (`MOMENTUM_DUMP_JUMP`)
   - Orbit gap & symmetry/baseline-step checks
5. **Deep Vetting (`deep-vet`)**:
   - All-sector TESS SPOC repeat-transit scan
   - Pixel-level **TPF in-transit minus out-of-transit difference imaging**, **Leave-One-Pixel-Out (LOPO)** BEB check, and **multi-aperture (`2×2`–`7×7` + outer sky-ring median) Earth-shine sky-background over-subtraction guard** (preferring 120-s TPFs)
   - Live **ExoFOP-TESS**, **SIMBAD (CfA TAP)**, and **ESA Gaia DR3** (parallax, RUWE, and spectroscopic-binary RV amplitude) cross-checks.

## Quickstart

```bash
# 1. Calibrate on known single-transit TESS discovery TOI-2180 b
uv run exoplanet-research calibrate

# 2. Scan unknown bright dwarf stars in TESS Sector 109 (or any sector)
uv run exoplanet-research hunt --sector 109 --limit 500 --offset 250 --max-tmag 13.5 --max-rstar 2.5 --workers 10

# 3. Deep-vet a surviving candidate (TPF difference image + Gaia DR3 + SIMBAD + all sectors)
uv run exoplanet-research deep-vet 425178414 --sector 109 --t0 4324.0770 --duration 10.56
```

## Checking trial periods offline

Use `periods` with two or more measured midpoints (BTJD), a template duration
(hours) and an orbital period range (days). Supply one standard SPOC
`*-<16-digit TIC>-*_lc.fits` file per sector in `data/fits`, or pass
`--fits-dir PATH`. Only matching files in this directory are examined.
The command makes no requests for missing sectors.

```bash
# HD 221647: three dips assumed to be the same type of event
uv run exoplanet-research periods 254289060 --events 3197.703181 3915.163462 4273.893616 --duration 5.71 --min-period 20 --max-period 360

# HD 18646: conditional opposite-eclipse check in the original period range
uv run exoplanet-research periods 425178414 --events 1416.77258489 4324.08020039 --duration 10.4 --min-period 71 --max-period 142 --opposite
```

The default model divides the first-to-last time interval by positive integers.
Each intermediate event must fall within 10% of the duration of a distinct
predicted centre. With `--opposite`, exactly two inputs are assumed to be
separated by an odd number of half periods. In both modes, the minimum event
spacing must exceed 2.1 durations to keep adjacent events out of the fit.

Results go to `results/periods/TIC<id>/same.json` or `opposite.json` (replaced
on the next run of that mode). Each trial lists additional centres between the
first and last usable exposure in each sector. Input events are skipped.

- Empty `windows` means no additional predicted centre in the available spans.
- `insufficient` means the fit lacked support. The depth is null.
- `measured` reports a signed depth in ppm. Positive values indicate dimming.
  A small depth alone does not rule out a period. Check noise, timing uncertainty
  and the shape of the event before interpreting it.

The template is a symmetric trapezoid with a flat fraction of 0.38 plus a local
quadratic trend. For a 10.4-hour dip, the fit uses ±16 hours, requiring at least
75% coverage within ±3 hours and 60% on **each** side from 6 to 16 hours.
Windows scale with duration. Counts use TIMEDEL, with at least four core samples
and five per side. Only positive finite PDCSAP values with QUALITY = 0 are used.
The method does not infer the source, model eclipse timing variations or fit an
eccentric orbit.

## Reading candidate quality flags

`PASS_A` is a screening priority, not a confirmation. The detector checks the fitted
event at the original cadence, since a populated 10-minute bin may contain only one
good exposure. The CSV and JSON fields `core_coverage`, `left_coverage` and
`right_coverage` estimate the fraction of expected samples in the fitting window
using the sector median cadence, capped at 1. These estimates assume a uniform cadence.

For fitted duration D, the following review thresholds apply.

- `SPARSE_CORE` means fewer than four good samples or less than 50% coverage within
  ±0.18 D of the midpoint.
- `SPARSE_BASELINE` means less than 35% coverage on either side, measured separately
  from 0.7 D to 2.2 D away from the midpoint.
- `FIT_AT_BOUND` marks a fitted time, depth or duration at a solver limit.

These flags cap an otherwise passing candidate at `PASS_B`. Existing rejection
rules still apply. `FIT_FAILED` marks a rejected unconverged or failed fit.
Inspect flagged light curves before using them to constrain a period.

Run offline regression tests with `uv run --frozen --offline python -m unittest discover -s tests -v`
after installing the locked environment.

## Project Structure

- `src/exoplanet_research/detector.py` — Detrending, matched-filter search, trapezoid fit, automated vetting
- `src/exoplanet_research/catalogs.py` — NASA Exoplanet Archive, ExoFOP CTOI, STScI MAST sector FITS fetcher
- `src/exoplanet_research/deep_vet.py` — Multi-sector search, TPF difference imaging, Gaia DR3 & SIMBAD checks
- `src/exoplanet_research/plotting.py` — 5-panel automated vetting diagnostic figures
- `src/exoplanet_research/cli.py` — CLI (`calibrate`, `hunt`, `deep-vet`)
- `docs/hunt_report.md` — Complete Sector 109–105 (100% each) survey log (60,850 SPOC targets) and calibration report
- `docs/candidates/` — Peer-reviewed individual discovery & forensic vetting dossiers
- `docs/submission_drafts.md` — Copy-paste-ready submission drafts for ExoFOP-TESS Notes, AAVSO VSX, and Planet Hunters TESS Talk

## Key Findings

- **[TIC 159737160 (TYC 3089-995-1)](research/TIC159737160/README.md)** — Independent recovery and follow-up analysis. [Ved Wanjare (9 October 2026)](https://doi.org/10.5281/zenodo.23250851) reported the Sector 52 and 80 dips and listed 109.977 days among the possible periods. [Tannenbaum Media (faschian, 13 December 2026)](https://exofop.ipac.caltech.edu/tess/edit_obsnotes.php?id=159737160) reported a possible third dip in Sector 40 and a provisional period of 109.9751 ± 0.0005 days in ExoFOP observing note 487627. Our reanalysis gives a trial period of 109.97517 days. The Sector 40 signal is sensitive to background corrections, and the planetary interpretation remains unconfirmed. [Candidate report](docs/candidates/TIC159737160_TYC3089_995_1.md)
- **[TIC 262590678 (`TYC 580-278-1`)](docs/candidates/TIC262590678_TYC580_278_1.md)** — **Independent Pre-TOI Two-Sector Warm Jupiter Recovery & Vetting (`0` TOI / `0` CTOI / `0` PHT Talk / `0` MAST TCEs; active TFOP-WG SG1 `LCO-Hal-0m4p` time series logged `2026-12-14` by `collins` at `P = 63.399675 d`, matching our independent `N = 4` period to 0.4 s!)** transiting an isolated solar twin ($T = 11.00$, $G = 11.45$, $d = 222.2\text{ pc}$, $M_G = 4.72$, $R_* = 1.015\,R_\odot$, `RUWE = 0.942`, nearest Gaia DR3 neighbor `G = 19.16` at `43.2″`): two identical `6.20 hr`, flat-bottomed (`flat = 0.763`), `~1.35%`-deep transits in **Sector 83** (`TESS-SPOC` FFI, `Cam 1/CCD 3`, `91.1–97.4σ`, `off = 0.068–0.077 px`) and **Sector 92** (`TESScut` 2D-plane SAP, `Cam 4/CCD 4`, `75.3–86.3σ`, symmetric-OOT TPF `off = 0.041 px = 0.86″`), joint **`119.6–124.4σ`** Claret fit (`R_p = 1.068 ± 0.008 R_J`, `b = 0.44`, `b ≤ 0.60` at 3σ, `χ²_red = 0.973`); 5-sector coverage (`S42/S56/S70/S83/S92`) eliminates all aliases except **`P = 63.3997 d` (`494 K`), `126.7993 d` (`392 K`), or `253.5987 d` (`311 K`)**; **18 Gaia DR3 RVS epochs** (`RV = -18.41 ± 0.41 km/s`, `p = 0.9052`) exclude all stellar companions (`< 49–78 M_J` at 3σ).
- **[HD 23484 (`HIP 17439` / `GJ 152` / `TIC 129887847`)](docs/candidates/HD23484_TIC129887847.md)** — **Temperate Giant Exoplanet Candidate (Independent Recovery & Deep Vetting; PHT [Subject 124241150](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2112/4121396))** transiting a naked-eye/binocular nearby K2V *Herschel*/DUNES debris-disk star ($V = 6.99$, $T = 6.19$, $K = 4.93$, $d = 16.17\text{ pc} = 52.7\text{ ly}$): `6,044 ± 27 ppm`, `4.46 hr` Sector 105 single transit (`20-s` Mandel-Agol `χ²_red = 1.022`, `99.1%` mirror-symmetric, `b = 0.971`, `R_p ≈ 9.8 R_⊕ ≈ 0.87 R_J`, `P_circ ≈ 173 d`, `T_eq ≈ 269–294 K`); dead-center `40.2σ` TPF stamp dip (`1,928`-star Cam4/CCD3 median `+18 ppm`); zero companions in Gaia DR3 (`<28.7″`, `RUWE = 1.011`) or 2019 VLT/SPHERE direct imaging (`Δmag = 13.9–15.3`, Bonavita et al. 2022, covering the `2.41″`-shifted 2026.5 sky position); 20+ years of AAT/CORALIE/Gaia RVs (`rms = 14 m/s`) rule out a grazing M-dwarf (`>295σ`) or brown dwarf (`>37σ`).
- **[HD 18646 (`HIP 13945` / `TIC 425178414` / `TIC 651969836`)](docs/candidates/HD18646_TIC425178414.md)** — Two eclipse-like dips in blended TESS photometry (S4 and S109). The S109 loss of light lies closer to A in the reanalysis. The source and orbital period remain uncertain. B merits spectroscopic follow-up. [Planet Hunters TESS discussion](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2107/4202789).
- **[CD-26 1162 B (`TIC 88481083`)](docs/candidates/CD-26_1162B_TIC88481083.md)** — Uncatalogued wide eclipsing hierarchical triple (`P = 3.46071 d`, 46 eclipses S105–S108, tidally locked RS CVn K-dwarf EB on 20.7″ / ~4,930 AU El-Badry 2021 companion; `-16.2σ` astrometric proof; corrects ExoMAST `S105–S107 TCE_1` host & half-period alias).
- **[TIC 146320922 (behind `TYC 5907-806-1` / `TIC 146320921`)](docs/candidates/TIC146320922_NEB_unmasking.md)** — Uncatalogued `P = 15.78428 d` `G + M` total-eclipse binary (`~4.0%` intrinsic depth, `RV = 43.39 ± 3.83 km/s`) unmasked via 3-sector quadratic astrometry (`-8.6σ`), resolving `ExoMAST S0107 TCE_1` (`7.8945 d` alias).
- **[TYC 6440-73-1 (`TIC 88338227`)](docs/candidates/TYC6440-73-1_TIC88338227.md)** — Independent 5-sector confirmation & 373-day ephemeris refinement (`P = 12.4374839 ± 0.0000181 d`, grazing EB characterization; extending Kandipati 2026).
- **[HD 221647 (`HIP 116315` / `TIC 254289060`)](docs/candidates/HD221647_TIC254289060.md)** — Uncatalogued bright nearby 7th-mag (`G = 7.35`, `66.8 pc`) long-period eclipsing `F8V` `SB2` (`3` clockwork `3.64%`, `5.71 hr` eclipses in S69/S96/S107; exact `2.000000 : 1` spacing → 8 allowed periods `P = 358.730 / n` d).
- **[CD-30 6 (`TIC 70788104` / `Blanco 1`)](docs/candidates/CD-30_6_Blanco1_TIC70788104.md)** — Uncatalogued long-period (`P ≥ 39.5 d`) eccentric (`e sin ω ≈ +0.121`) total-eclipse binary member of the young ~100 Myr Blanco 1 open star cluster (`8.15%`, `11.40 hr` S107 primary + TPF-verified `0.438%`, `8.94 hr`, `44σ` S106 secondary; `Gaia DR3 RVamp = 25.0 km/s`).
- **[TYC 7012-607-1 (`TIC 178153666`)](docs/candidates/TIC178153666_TYC7012-607-1.md)** — Unmasks 2026 long-period planetary candidate (`P = 21.379 d`, T. Ryan 2026, Zenodo) as an eccentric `2 + 1` grazing twin eclipsing triple (`φ_sec = 0.4281`, `e ≥ 0.113`) with direct 8-year detection of both **in-phase 3-body ETV** (`+14 min` jump S97→S106) and **monotonic dynamical apsidal precession** (`+9.94 ± 1.75 s/orbit`, `+5.7σ`).
- **[Survey Log & Forensic Audits](docs/hunt_report.md)** — 100% completion of Sectors 109–105 SPOC 2-minute targets (`60,850` stars) plus **7 full Virgin `TESS-SPOC` FFI Sectors (S86–S80: `1,027,673` FFI-only stars pre-filtered → `93,251` prime dwarfs scanned; `154,101` stars total!)**, including honest pre-submission retractions of starspot/asteroid/Earth-shine/grazing-EB false positives.
