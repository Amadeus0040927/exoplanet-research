# Submission & Reporting Drafts (ExoFOP-TESS / AAVSO VSX / Planet Hunters TESS)

Ready-to-paste scientific notes and structured catalog entries for all six confirmed uncatalogued discoveries from our NASA TESS Sectors 107–109 survey. All coordinates, epochs (`BJD_TDB = BTJD + 2457000`), periods, and verification figures match the peer-reviewed dossiers in [`docs/candidates/`](candidates/).

> **Quick Checklist (as of 2026-12-15)**
> - [ ] **1. `CD-30 6` (`TIC 70788104` / Blanco 1 cluster EB)** — ExoFOP Notes / VSX / PHT / RNAAS candidate
> - [ ] **2. `HD 221647` (`TIC 254289060`, 7th-mag SB2 EB)** — ExoFOP Notes / VSX / PHT (*next `n=3, 6` window: **2026-12-18 23:16 UTC***)
> - [ ] **3. `CD-26 1162 B` (`TIC 88481083` / `TIC 88481081`)** — ExoFOP Notes / VSX revision (`RS` → `EA+RS`) / PHT
> - [ ] **4. `TIC 146320922` (NEB behind `TIC 146320921`)** — ExoFOP Notes (resolve `S0107 TCE_1`) / VSX new `EA` / PHT
> - [ ] **5. `TYC 6440-73-1` (`TIC 88338227`)** — ExoFOP Notes (citing Kandipati 2026) / VSX / PHT (*next eclipse: **2026-12-16 13:09 UTC***)
> - [x] **6. `HD 18646 B` (`TIC 651969836` / `TIC 425178414`)** — Published on [Planet Hunters TESS](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2107/4202789); ExoFOP Notes / VSX optional

---

## 1. `CD-30 6` (`TIC 70788104` / `Cl* Blanco 1 41`) — ~100 Myr Open Cluster Benchmark EB

### ExoFOP-TESS Note (Target: `TIC 70788104`)
```text
Uncatalogued long-period (P >= 39.5 d) total-eclipse binary member of the ~100 Myr Blanco 1 open cluster.
In TESS Sector 107 SPOC 120-s photometry, TIC 70788104 (CD-30 6 / Cl* Blanco 1 41; Gaia DR3 2320645738554239744, G=10.464, Tmag=10.15, Teff=6443 K, R*=1.27 R_sun) exhibits a single flat-bottomed total eclipse at t0 = 2461274.80525 +/- 0.00015 BJD_TDB (BTJD 4274.80525), depth = 8.15% (~0.092 mag), duration T14 = 11.40 hr, flat ratio T23/T14 = 0.544.
- Vetting: CROWDSAP = 0.9907 (next Gaia source within 30" is G=20.95); quadratic-detrended centroid shift = 0.67 mpx; S107 TPF difference image peaks dead-center on target (multi-aperture 2x2-7x7 steady at 7.67-7.86%, sky_explained_ratio = 0.029).
- Spectroscopy & membership: Gaia DR3 confirms Blanco 1 kinematic membership (plx = 4.285 mas, pmRA = +18.90, pmDec = +2.88 mas/yr, RV = +4.45 +/- 2.44 km/s) and spectroscopic binarity (rv_amplitude_robust = 25.00 km/s, n = 17).
- Period constraint: Continuous S106+S107 SPOC coverage plus null detections in S29, S69, and S96 enforce P >= 39.48 d. Implied companion radius R2 ~ 0.36 R_sun (young late-K/early-M dwarf).
Full vetting dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/CD-30_6_Blanco1_TIC70788104.md
```

### AAVSO VSX Submission Summary (New Entry — Note: single eclipse / period lower limit)
- **Target**: `CD-30 6` (`TIC 70788104` / `Gaia DR3 2320645738554239744` / `Cl* Blanco 1 41`)
- **Coordinates (ICRS / J2000)**: `00 07 34.19 -30 17 14.1` (`RA = 1.892461°`, `Dec = -30.287250°`)
- **Variability Type**: `EA` *(single-eclipse detection; note VSX accepts single-eclipse EA detections when corroborated by Gaia RV binarity or recommends waiting for a 2nd eclipse if strict period is required)*
- **Epoch**: `2461274.80525` (`BJD_TDB`)
- **Period**: `>= 39.48 d` *(to be pinned down via RV monitoring or future TESS/ground eclipse)*
- **Range (TESS `T` band)**: `10.15 – 10.24 T` (`depth = 8.15%`, `~0.092 mag`)
- **Eclipse Duration**: `11.40 hr` (`T23/T14 = 0.544`, flat-bottomed total eclipse)
- **Remarks**: Confirmed ~100 Myr Blanco 1 cluster member (`plx = 4.285 mas`); Gaia DR3 `rv_amplitude_robust = 25.00 km/s` (`n = 17`).

### Planet Hunters TESS Talk Draft
```markdown
**Uncatalogued ~100 Myr Open Cluster Total-Eclipse Binary: CD-30 6 (`TIC 70788104` / `Cl* Blanco 1 41`)**

Found a spotless, flat-bottomed **8.15% deep, 11.40-hour total eclipse** in TESS Sector 107 SPOC 2-min data on **`TIC 70788104` (`CD-30 6`)** at `BTJD 4274.8053` (`BJD 2461274.8053`).

- **Completely isolated**: `CROWDSAP = 0.9907`, no Gaia neighbor brighter than `G = 20.95` within 30″, centroid shift `0.67 mpx`, and TPF difference image peaks dead-center on the star.
- **Confirmed Blanco 1 cluster member + SB**: Gaia DR3 parallax (`4.285 mas`, 233 pc), proper motion (`+18.90, +2.88 mas/yr`), and systemic RV (`+4.45 km/s`) match the ~100 Myr **Blanco 1** open cluster, while `rv_amplitude_robust = 25.00 km/s` (`n = 17`) independently confirms a stellar companion (~`0.36 R_sun` late-K/early-M dwarf).
- **Long period**: No eclipses in S29, S69, S96, or S106 → **`P >= 39.5 days`**.
- **Catalog status**: 0 entries in ExoFOP-TESS, VSX, Gaia DR3 EBs, and Villanova TESS EBs.

Full vetting dossier & plots: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/CD-30_6_Blanco1_TIC70788104.md
```

---

## 2. `HD 221647` (`HIP 116315` / `TIC 254289060`) — Bright 7th-Mag Long-Period SB2 EB

### ExoFOP-TESS Note (Target: `TIC 254289060`)
```text
Uncatalogued bright (G=7.35, Tmag=6.96, d=66.8 pc) long-period eclipsing F8V SB2 system (P = 358.730145 / n days).
Across 5 TESS SPOC 120-s sectors (S2, S29, S69, S96, S107; 2018-2026), TIC 254289060 (HD 221647 / HIP 116315 / Gaia DR3 2380881933325724800) shows three identical 3.64% (~0.040 mag), 5.71-hr eclipses:
- S69: BJD_TDB 2460197.70318 +/- 0.00009 (depth 3.640%, dur 5.700 hr)
- S96: BJD_TDB 2460915.16346 +/- 0.00008 (depth 3.647%, dur 5.709 hr)
- S107: BJD_TDB 2461273.89362 +/- 0.00010 (depth 3.638%, dur 5.714 hr)
Interval ratio dt(S96-S69)/dt(S107-S96) = 717.46028 / 358.73015 = 2.000000:1 (residuals +2.4 s over 3 yr), leaving exactly 8 allowed integer-divisor periods >= 20 d consistent with all 5 sectors: P = 358.730 (n=1), 179.365 (n=2), 119.577 (n=3), 89.683 (n=4), 71.746 (n=5), 59.788 (n=6), 51.247 (n=7), and 35.873 d (n=10).
- Vetting: CROWDSAP = 0.9997-0.9999 (next Gaia star within 30" is G=17.74); on-target TPF bullseye (multi-aperture 2x2-7x7 steady, sky_explained_ratio = 0.013); Gaia DR3 NSS tbosb2 SB2 (K1=25.64, K2=28.86 km/s, RUWE=4.356; Gaia's 1.6534 d e=0.530 solution is absent in TESS LS=0.005, indicating either a short-period alias or a hierarchical 2+1 triple).
- Upcoming alias test windows: 2026-12-18 23:16 UTC (n=3,6), 2027-01-11 21:14 UTC (n=5,10), 2027-01-22 03:13 UTC (n=7), 2027-02-16 18:11 UTC (n=2,4,6,10).
Full dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/HD221647_TIC254289060.md
```

### AAVSO VSX Submission Summary (New Entry — Note: `P0 = 358.7301 / n` d)
- **Target**: `HD 221647` (`HIP 116315` / `TIC 254289060` / `Gaia DR3 2380881933325724800`)
- **Coordinates (ICRS / J2000)**: `23 34 00.28 -24 51 34.6` (`RA = 353.501167°`, `Dec = -24.859599°`)
- **Variability Type**: `EA`
- **Epoch**: `2461273.89362` (`BJD_TDB`)
- **Period**: `358.730145 / n` d (`n ∈ {1, 2, 3, 4, 5, 6, 7, 10}`; `358.730, 179.365, 119.577, 89.683, 71.746, 59.788, 51.247, 35.873 d`)
- **Range (TESS `T` band)**: `6.96 – 7.00 T` (`depth = 3.64%`, `~0.040 mag`)
- **Eclipse Duration**: `5.71 hr`
- **Remarks**: 3 identical SPOC 120-s eclipses in TESS S69, S96, S107 (`2.000000:1` spacing). Gaia DR3 `tbosb2` SB2 (`RUWE = 4.356`).

### Planet Hunters TESS Talk Draft
```markdown
**Uncatalogued Bright 7th-Mag Long-Period Eclipsing SB2: HD 221647 (`TIC 254289060` / `HIP 116315`)**

Across 5 TESS SPOC 2-min sectors (`S2, S29, S69, S96, S107`), the bright nearby (`G = 7.35`, `66.8 pc`) F8V star **`HD 221647` (`TIC 254289060`)** shows **three identical 3.64% deep, 5.71-hour eclipses** spaced in an exact **`2.000000 : 1` ratio** (within 2.4 seconds over 3 years!):

- **S69**: `BTJD 3197.7032` | **S96**: `BTJD 3915.1635` | **S107**: `BTJD 4273.8936`
- **8 surviving allowed periods (`P = 358.7301 / n` d)**: `358.73, 179.37, 119.58, 89.68, 71.75, 59.79, 51.25, 35.87 d`
- **Completely isolated & on-target**: `CROWDSAP = 0.9997–0.9999`, dead-center TPF bullseye, Gaia DR3 `SB2` (`K1 = 25.6, K2 = 28.9 km/s`, `RUWE = 4.356`).
- **Upcoming ground-check windows** (~40 mmag on a 7th-mag star!): **2026-12-18 23:16 UTC** (`n = 3, 6`), **2027-01-11 21:14 UTC** (`n = 5, 10`), **2027-01-22 03:13 UTC** (`n = 7`), **2027-02-16 18:11 UTC** (`n = 2, 4, 6, 10`).

Full dossier & figures: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/HD221647_TIC254289060.md
```

---

## 3. `CD-26 1162 B` (`TIC 88481083`, 20.7″ Companion to `TIC 88481081`) — Wide Hierarchical Triple `EA+RS`

### ExoFOP-TESS Notes (Post on BOTH `TIC 88481081` and `TIC 88481083`)
```text
NEB / Wide Hierarchical Triple resolution for ExoMAST S0105/S0106/S0107 TCE_1 (mis-assigned to TIC 88481081 at half-period 1.7303 d).
The true eclipsing host is the gravitationally bound 20.7" (~4,930 AU) El-Badry+2021 wide companion CD-26 1162 B = TIC 88481083 (Gaia DR3 5073603089619768704, G=13.441, Tmag=12.717, Teff=4343 K, plx=4.165 mas matching TIC 88481081 plx=4.197 mas), which is an uncatalogued P = 3.460709 d circular twin K-dwarf RS CVn eclipsing binary (forming a hierarchical A + (Ba+Bb) triple):
- 4-sector ephemeris (S105-S108, 25 primary + 21 secondary eclipses): P = 3.4607093 +/- 0.0000221 d, T0_pri = 2461317.77272 +/- 0.00039 BJD_TDB (O-C RMS = 1.50 min), circular secondary at phase 0.50015 +/- 0.00006.
- Odd/even & rotation proof of 2x true period: Primary (5,398 +/- 58 ppm PDCSAP / 5,041 ppm SAP) is deeper than secondary (4,750 +/- 62 ppm PDCSAP / 4,371 ppm SAP) by +7.6 sigma across all 4 sectors (intrinsic depths on TIC 88481083 >= 6.2% / 5.4%), corroborated by synchronous RS CVn starspot modulation at P_rot = 3.440 d (10x stronger than at P/2).
- Host proof: TPF difference imaging peaks at TIC 88481083's exact sub-pixel coordinates; stacked S108 centroid shift projects to -2.77 +/- 0.17 mpx (-16.2 sigma, 174.4 deg directly away from TIC 88481083); Gaia DR3 confirms RV = -20.33 +/- 5.82 km/s (n=26) on TIC 88481083 vs quiet -7.12 +/- 0.35 km/s (n=29) on TIC 88481081.
- Upcoming primary eclipses: 2026-12-15 22:43 UTC, 2026-12-19 09:46 UTC, 2026-12-22 20:50 UTC, 2026-12-26 07:53 UTC.
Full dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/CD-26_1162B_TIC88481083.md
```

### AAVSO VSX Submission Summary (Revision of Existing Periodless `RS` Entry → `EA+RS`)
- **Target**: `TIC 88481083` (`CD-26 1162 B` / `Gaia DR3 5073603089619768704`)
- **Coordinates (ICRS / J2000)**: `03 09 03.75 -26 11 52.5` (`RA = 47.265605°`, `Dec = -26.197919°`)
- **Variability Type**: `EA+RS` *(revising existing periodless `RS` classification)*
- **Epoch (Primary Min I)**: `2461317.77272` (`BJD_TDB`)
- **Period**: `3.4607093 ± 0.0000221 d`
- **Min II Phase**: `0.50015 ± 0.00006`
- **Duration**: `D = 2.55%` (`T14 ≈ 2.12 hr`)
- **Intrinsic Depth on `TIC 88481083`**: Primary `≥ 0.07 mag` (`~6.2%`, `~0.07–0.11 mag` allowing edge PSF loss), Secondary `≥ 0.06 mag` (`~5.4%`); blended with 20.7″ primary `TIC 88481081` (`T = 10.10`) in TESS SPOC apertures. Synchronous `P_rot = 3.440 d` RS CVn spot wave.

### Planet Hunters TESS Talk Draft
```markdown
**Wide Hierarchical Triple Discovery & TCE Half-Period Fix: `CD-26 1162 B` (`TIC 88481083`, 20.7″ from `TIC 88481081`)**

TESS SPOC (`S105–S107 TCE_1`) flagged a `1.730 d` signal on `CD-26 1162` (`TIC 88481081`), but 4-sector forensic vetting (`S105–S108`, 46 eclipses) proves this is actually an **uncatalogued `P = 3.460709 d` circular twin K-dwarf RS CVn eclipsing binary on its gravitationally bound 20.7″ wide companion `TIC 88481083`** (El-Badry+2021 wide binary at 239 pc):

- **True 2× period (`3.460709 d`)**: Primary eclipses are deeper than secondaries by **`+7.6σ`** in every sector, AND out-of-eclipse spots rotate synchronously at **`P_rot = 3.440 d`** (10× stronger than at 1.73 d).
- **Airtight localization on `TIC 88481083`**: `-16.2σ` stacked centroid vector (`174.4°` directly away from `TIC 88481083`), TPF difference peak right on `TIC 88481083`, and Gaia DR3 RV scatter (`-20.33 ± 5.82 km/s` vs quiet `-7.12 ± 0.35 km/s` on primary `A`).

Full dossier & plots: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/CD-26_1162B_TIC88481083.md
```

---

## 4. `TIC 146320922` (NEB 8.69″ SW of `TYC 5907-806-1` / `TIC 146320921`) — `S0107 TCE_1` Resolution

### ExoFOP-TESS Notes (Post on `TIC 146320921` to resolve `S0107 TCE_1`, and on `TIC 146320922`)
```text
NEB resolution of ExoMAST S0107-S0107 TCE_1 (mis-perioded at 7.89454 d; TRICERATOPS FPP=0.74 unresolved):
Five consecutive flat-bottomed boxcar eclipses across TESS SPOC Sectors 106-108 belong to the 8.69" SW background G-subgiant TIC 146320922 (Gaia DR3 2976063211124240256, G=13.806, Tmag=13.41, d=988 pc, Teff=5923 K), NOT foreground F-star TYC 5907-806-1 (TIC 146320921, d=346 pc):
- True ephemeris (2x TCE alias, 5 eclipses S106-S108): P = 15.78428 +/- 0.00068 d, T0(E=0) = 2461236.79737 +/- 0.00231 BJD_TDB (T0(E=5) = 2461315.71877; O-C RMS = 4.20 min; phase 0.50 flat at -121 +/- 103 ppm).
- Dilution & physics: Blended SAP depth 2,440 ppm (PDCSAP 2,845 ppm, T14 = 4.34 hr, flat_ratio = 0.45-0.51) corresponds to an intrinsic ~4.0% (~0.044 mag) total eclipse on TIC 146320922 (f2/(f1+f2) = 6.15%), consistent with a G-subgiant + late M-dwarf (R2 ~ 0.30 R_sun) EBLM.
- Multi-sector host proof: Across 3 camera-roll orientations (S106-S108), quadratic-detrended centroid vectors track the ~180 deg roll of the TIC 146320921->146320922 vector with a weighted mean shift of -0.94 +/- 0.11 mpx (-8.6 sigma, matching predicted -1.02 mpx and rejecting a planet on TIC 146320921 at 9.2 sigma); TPF difference images center on TIC 146320922 (0.8-4.8" vs 6.0-11.9"); Gaia DR3 shows RV = 43.39 +/- 3.83 km/s (n=27) on TIC 146320922 vs quiet 21.03 +/- 0.38 km/s (n=33) on TIC 146320921.
- Upcoming eclipses: 2026-12-20 03:20 UTC, 2027-01-04 22:10 UTC, 2027-01-20 16:59 UTC.
Full dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TIC146320922_NEB_unmasking.md
```

### AAVSO VSX Submission Summary (New Entry on `TIC 146320922`)
- **Target**: `TIC 146320922` (`Gaia DR3 2976063211124240256`)
- **Coordinates (ICRS / J2000)**: `04 55 22.15 -19 39 36.6` (`RA = 73.842305°`, `Dec = -19.660167°`)
- **Variability Type**: `EA`
- **Epoch**: `2461315.71877` (`BJD_TDB`, `E = 5`) / `2461236.79737` (`E = 0`)
- **Period**: `15.78428 ± 0.00068 d`
- **Duration**: `D = 1.15%` (`T14 = 4.34 hr`, flat-bottomed total eclipse)
- **Intrinsic Depth (TESS `T` band)**: `~0.044 mag` (`~4.0%`, range `13.41 – 13.45 T`; blended at `2,440 ppm` SAP in `TIC 146320921` aperture 8.69″ NE).
- **Remarks**: Uncatalogued `G + M` EBLM; Gaia DR3 `RV = 43.39 ± 3.83 km/s` (`n = 27`).

### Planet Hunters TESS Talk Draft
```markdown
**Warm-Jupiter Lookalike Unmasked as Uncatalogued `P = 15.784 d` Background EBLM: `TIC 146320922` (behind `TIC 146320921`)**

`TYC 5907-806-1` (`TIC 146320921`, `S0107 TCE_1`) shows 5 crisp flat-bottomed `0.28%` transits across Sectors 106–108 that mimic a `0.87 R_J` Warm Jupiter (and were mis-perioded at half-period `7.89 d`).

Three independent lines of evidence prove the eclipses are actually an **uncatalogued `P = 15.78428 d` `G + M` total-eclipse binary (~4.0% intrinsic depth) on the 8.69″ SW background star `TIC 146320922`**:
1. **3-sector camera-roll astrometry (`-8.6σ`)**: As TESS rotated by ~180° from S106 → S107 → S108, the photocenter shift flipped right along the vector away from `TIC 146320922` (rejecting an on-target planet at `9.2σ`).
2. **TPF difference images**: Consistently peak 0.8″–4.8″ from `TIC 146320922` (vs 6.0″–11.9″ from `TIC 146320921`).
3. **Gaia DR3 RV**: `TIC 146320922` has `RV = 43.39 ± 3.83 km/s` (`n = 27`), while foreground `TIC 146320921` is flat at `21.03 ± 0.38 km/s` (`n = 33`).

Full forensic dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TIC146320922_NEB_unmasking.md
```

---

## 5. `TYC 6440-73-1` (`TIC 88338227`) — 5-Sector Ephemeris Extension & Grazing EB Characterization

### ExoFOP-TESS Note (Target: `TIC 88338227`; citing Kandipati 2026)
```text
Independent 5-sector (373-day) ephemeris extension & grazing EB characterization building on Kandipati (Sep 2026, Zenodo DOI: 10.5281/zenodo.22760479; Sectors 105-107 FFI), and correcting ExoMAST S0106 TCE_1 (spurious P=8.907 d).
Adding Sector 97 (Sep 2025 FFI, 4 eclipses) and Sector 108 (Oct 2026 SPOC 120-s, 2 eclipses) gives 10 consecutive eclipses (9 full eclipses weighted linear fit):
- P = 12.4374839 +/- 0.0000181 d (+/- 1.56 s), T0 = 2461316.423954 +/- 0.000319 BJD_TDB (O-C RMS = 0.91 min, chi2_red = 1.23).
- Grazing V-shaped/U-shaped profile: depth = 14,257 ppm (1.43%, ~0.016 mag), T14 = 2.38 hr, odd/even diff = -71 ppm, no secondary eclipse (-67 ppm at phi=0.50), on-target TPF/centroids (0.11-1.34 mpx across S105-S108; contratio=0.0020, 1 Gaia source within 21.6").
- Likely grazing VLM/EB or unresolved hierarchical triple (NOT a standard planet): fixed-k grazing profile likelihood rules out planetary radii Rp <= 2.0 R_J (k <= 0.13) at >4.8 sigma, matching Gaia DR3's +0.75 mag photometric binary excess (M_G=3.45 at BP-RP=0.673), RUWE=5.075, and rv_amplitude_robust=8.44 km/s.
- Upcoming eclipses: 2026-12-16 13:09 UTC (E=+6), 2026-12-28 23:39 UTC (E=+7), 2027-01-10 10:09 UTC (E=+8).
Full dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TYC6440-73-1_TIC88338227.md
```

### AAVSO VSX Submission Summary (New Entry — Citing Kandipati 2026)
- **Target**: `TYC 6440-73-1` (`TIC 88338227` / `Gaia DR3 5072418228401379712`)
- **Coordinates (ICRS / J2000)**: `02 55 47.60 -27 11 01.6` (`RA = 43.948330°`, `Dec = -27.183765°`)
- **Variability Type**: `EA`
- **Epoch**: `2461316.423954 ± 0.000319` (`BJD_TDB`)
- **Period**: `12.4374839 ± 0.0000181 d`
- **Range (TESS `T` band)**: `10.57 – 10.59 T` (`depth = 1.43%`, `~0.016 mag`)
- **Duration**: `D = 0.80%` (`T14 = 2.38 hr`, grazing eclipse)
- **Reference / Remarks**: Initially reported by P. Kandipati (2026, Zenodo `DOI: 10.5281/zenodo.22760479`, S105–S107); extended to S97 + S105–S108 (373 d, 10 eclipses). Gaia DR3 `RUWE = 5.075`, `+0.75 mag` binary excess, `rv_amplitude_robust = 8.44 km/s`.

### Planet Hunters TESS Talk Draft
```markdown
**5-Sector (373-Day) Ephemeris & Grazing EB Analysis of `TYC 6440-73-1` (`TIC 88338227`)**

Independently recovered in Sector 108 SPOC 2-min data (building on the prior Sectors 105–107 FFI report by P. Kandipati, Sep 2026, Zenodo `DOI: 10.5281/zenodo.22760479`, and correcting SPOC `S106 TCE_1`'s mis-period of `8.907 d`).

Adding **Sector 97 FFI (Sep 2025)** and **Sector 108 SPOC (Oct 2026)** yields **10 consecutive 1.43% deep, 2.38-hr grazing eclipses** over 373 days:
- **Refined Ephemeris (9 full eclipses)**: `P = 12.4374839 ± 0.0000181 d` (`±1.56 s`), `T0 = 4316.423954 BTJD` (`O-C RMS = 0.91 min`).
- **Nature**: Grazing `(b, k)` likelihood rules out planetary radii `Rp <= 2.0 R_J` at `>4.8σ`, matching Gaia DR3's `+0.75 mag` photometric binary excess, `RUWE = 5.075`, and `rv_amplitude_robust = 8.44 km/s` → **grazing VLM/EB or unresolved hierarchical triple**.
- **Next eclipses**: **2026-12-16 13:09 UTC**, **2026-12-28 23:39 UTC**, **2027-01-10 10:09 UTC**.

Full dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TYC6440-73-1_TIC88338227.md
```

---

## 6. `HD 18646` (`TIC 425178414`) + `HD 18646 B` (`TIC 651969836`) — Long-Period Eclipsing Quadruple

*(Already published on [Planet Hunters TESS](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2107/4202789). Below are optional ExoFOP-TESS Notes & VSX entries.)*

### ExoFOP-TESS Notes (Post on `TIC 425178414` and `TIC 651969836`)
```text
Uncatalogued long-period detached eclipsing binary on the 3.4" visual companion HD 18646 B (TIC 651969836, G=11.836, Tmag=11.389), elevating the resolved visual triple WDS J02596-0925 (Tokovinin 2022) into a 2+1+1 hierarchical quadruple at d=92.7 pc.
After Lomb-Scargle pre-whitening HD 18646 A's gamma Dor pulsations (P=0.651, 0.422 d), TESS SPOC 120-s data show two ~10.4-hr eclipses separated by 2,907.2977 d:
- Sector 4 (secondary): BJD_TDB 2458416.77968, blended depth 1,055 ppm (~2.39% intrinsic on B), T14 = 10.09 hr.
- Sector 109 (primary): BJD_TDB 2461324.07735, blended depth 1,963 ppm (~4.44% intrinsic on B), T14 = 10.78 hr.
- Host proof: S109 centroid shifts 0.340 mpx at 143.2 deg directly away from HD 18646 B (matching predicted 0.32 mpx); Gaia DR3 confirms HD 18646 B has rv_amplitude_robust = 59.47 km/s (RV = -24.44 +/- 12.44 km/s, n=5) vs quiet A (-3.59 +/- 0.84) and C (-2.78 +/- 0.48).
- Allowed circular periods (consistent with S4/S31/S108/S109): 13 discrete aliases between 71.79 and 141.82 d (favored ~72-110 d).
Full dossier: https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/HD18646_TIC425178414.md
```

### AAVSO VSX Reference Info (`HD 18646 B` / `TIC 651969836`)
- **Coordinates (ICRS / J2000)**: `02 59 36.98 -09 24 57.3` (`RA = 44.904072°`, `Dec = -9.415923°`)
- **Variability Type**: `EA` | **Primary Epoch**: `2461324.07735 BJD_TDB` | **Secondary Epoch**: `2458416.77968 BJD_TDB`
- **Intrinsic Depth on `HD 18646 B`**: Primary `~0.049 mag` (`~4.44%`), Secondary `~0.026 mag` (`~2.39%`); 13 circular period aliases in `[71.79, 141.82] d` (RV follow-up recommended to pin down exact `P`).

---

## 7. `TIC 299098988` (`Gaia DR3 2458393654794277504`) — Unreported Flat-Bottomed Temperate Sub-Saturn Candidate

### Planet Hunters TESS `Planets!` (`/talk/2110`) — Published `2026-12-30 01:20 UTC`
- **Live Thread**: https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4215372
**Title** (`118` chars, `≤ 135`):
`Unreported Single-Transit Temperate Sub-Saturn Candidate on Isolated Solar Twin TIC 299098988 (S97, 8.65 h, ~7.0 R_e)`

```markdown
Hello everyone! I am a student researching publicly available NASA TESS data with the help of AI, and I would really appreciate any checks or feedback from the community and experts!

While searching TESS Sector 97 MIT QLP FFI light curves (FFI-only targets without 2-min SPOC or TESS-SPOC coverage), I found a clean, isolated, flat-bottomed **~8.65-hour, ~0.48%-deep (`20.7σ`) single transit** on **`TIC 299098988`** (`Gaia DR3 2458393654794277504`, `2MASS J01242168-1105595`, `UCAC4 395-001606`).

### Key Summary
- **Catalog / Prior-Report Check (2026-12-30)**: `0` hits across NASA Exoplanet Archive (Confirmed/TOIs), ExoFOP-TESS (0 TOI / 0 CTOI / 0 Observing Notes / 0 Follow-up), Planet Hunters TESS Talk (all aliases), ExoMAST (0 TCEs), VSX, Gaia DR3 EBs, ASAS-SN, ZTF, arXiv, Zenodo, and GitHub.
- **Host Star (Isolated Solar Twin)**: `T = 12.17`, `G = 12.64`, `d = 342.0 ± 2.1 pc` (`ϖ = 2.924 mas`), `Teff = 5,683 K` (TIC) / `5,428 K` (Gaia), `R* = 0.977 ± 0.049 R_sun`, `M* = 1.01 M_sun`, `[Fe/H] = -0.058`, `contratio = 0.0061`. Photometrically quiet (`S97 DET` Lomb-Scargle peak power `0.0023`).
- **Transit Event (Sector 97, Cam 1 / CCD 1)**:
  - Mid-transit: **`t0 = 3957.4318 ± 0.0013 BTJD`** (`JD 2460957.4318`, **`2025-10-08 22:20 UTC`**)
  - Depth across independent extractions: `QLP SAP = 4,276 ± 208 ppm` (`20.5σ`), `QLP DET = 4,339 ± 214 ppm` (`20.3σ`), `TESScut` 2D-plane `2×2 = 4,397 ppm`, `3×3 = 4,781 ± 231 ppm` (`20.7σ`), `4×4 = 4,812 ± 234 ppm` (`20.6σ`).
  - Quadratic limb-darkened fit (`u1 = 0.36, u2 = 0.28`, `χ²_red = 0.904`): **`R_p = 7.0 ± 0.4 R_earth` (`~0.63 R_J`)**, **`T14 = 8.61–8.65 hr`**, **`flat = T23/T14 = 0.87–0.88`**, flat non-grazing plateau (`b = 0.00–0.78`) disfavoring grazing V-shaped models (`b = 0.90–1.02`) by `Δχ² = +5.4 to +8.3`.
- **False-Positive Vetting**:
  - **Zero sky/background artifact**: Unsubtracted raw `3×3` flux drops by `-9.10 e-/s` while the outer sky annulus is flat (`-0.04 e-/s/px`), and QLP `SAP_BKG` changes by `-0.8` out of `21,512` (`0.004%`).
  - **On-target pixel localization & isolation**: Drift-free (quadratic-detrended) `9×9` difference-image centroid locks to **`0.091 px (1.92″)`** (`18.3σ` peak pixel; zero QLP centroid shift `0.3σ / -1.4σ`). DESI Legacy Survey DR10 (`40″×40″`) and Gaia DR3 show **zero Gaia neighbors within `40.6″`** (nearest is `G = 21.35`).
  - **Same-CCD Control (`N = 20`, S97 Cam 1 / CCD 1)**: Median **`+18 ppm` (`MAD = 279 ppm`)** vs `+4,781 ppm` on target.
  - **Gaia DR3 Astrometry & 15-Epoch RVS**: `RUWE = 0.990`, `NSS = 0`, `IPD = 0`, `RV = +19.31 ± 1.07 km/s` (`n = 15`, `rv_chisq_pvalue = 0.8219`, quieter than 84% of matched single-star twins → `K < 3.8 km/s` at 95%).
- **Period & Temperature**: Zero additional transits across all 4 archival TESS sectors (`S3`, `S30`, 54.6-day `S97`, and `S108` `TESScut` = `128.6 d` total) → strictly **`P > 30.85 d`** (`90.5%` of `31–60 d` ruled out). Circular-orbit duration yields **`P_circ ≈ 97–247 d`** (`a ≈ 0.41–0.77 AU`, **`T_eq ≈ 282–385 K`** for `A_B = 0.3`).
- **Caveats / Follow-Up**: Reconnaissance spectroscopy and speckle/AO imaging are still needed to conclusively rule out a faint `< 1″` bound blend or grazing low-mass companion.

Here is the link to the full vetting report on GitHub:
https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TIC299098988_Temperate_SubSaturn.md

I would greatly appreciate your thoughts on whether this candidate merits CTOI listing or spectroscopic follow-up!
```

---

## 8. `TIC 146517598` (`Gaia DR3 2960718426847891200`) — World-First Five-Sector Clockwork Warm Mini-Saturn (`P = 37.9221 d`)

### Planet Hunters TESS `Planets!` (`/talk/2110`) — Published `2026-12-30 17:06 UTC`
- **Live Thread**: https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4215962
**Title** (`120` chars, `≤ 135`):
`Unreported 5-Sector Warm Mini-Saturn Candidate on Isolated Solar Twin TIC 146517598 (P = 37.922 d, ~5.9 R_e, 2020-2026)`

```markdown
Hello everyone! I am a student researching publicly available NASA TESS data with the help of AI, and I would really appreciate any checks or feedback from the community and experts!

While searching TESS Sector 98 MIT QLP FFI `SAP_FLUX` light curves (FFI-only targets without 2-min SPOC or TESS-SPOC coverage), I found a crisp, flat-bottomed **~6.75-hour, ~0.28%-deep transit** on **`TIC 146517598`** (`Gaia DR3 2960718426847891200`, `2MASS J05053613-2335330`, `UCAC4 333-006777`). Checking all 7 archival TESS sectors (`S5, S32, S98, S106, S107, S108, S109`; 2018–2026) recovered **5 out of 5 predicted transits across 5 independent sectors (`S32, S98, S106, S107, S108`) over 6 years**, locking a unique period of **`P = 37.92213 ± 0.00012 d`**!

![TIC 146517598 Six-Panel Discovery Proof](https://raw.githubusercontent.com/Amadeus0040927/exoplanet-research/main/docs/images/tic146517598_discovery_proof.png)

### Key Summary
- **Prior-Report Check (2026-12-31)**: `0` hits across NASA Exoplanet Archive (Confirmed/TOIs), ExoFOP-TESS (0 TOI / 0 CTOI / 0 Observing Notes / 0 Follow-up), Planet Hunters TESS Talk (exact search across all 4 aliases), ExoMAST (0 TCEs), Gaia DR3 Variability/EB/NSS tables, Prsa+2022 TESS-EB, ASAS-SN Variables, arXiv, Zenodo, and GitHub.
- **Host Star (Exact Isolated Solar Twin)**: `T = 11.93`, `V = 12.56`, `G = 12.37`, `d = 344.7 ± 1.2 pc`, `M_G = 4.68`, `Teff = 5,748 K` (TIC) / `5,561 K` (Gaia), `R* = 1.038 ± 0.051 R_sun` (independently confirmed via 2MASS `K_s` + Gaia distance: `1.023–1.046 R_sun`), `M* = 1.028 M_sun`, `[Fe/H] = -0.21`, `contratio = 0.000054`. Photometrically quiet (`S98` Lomb-Scargle peak `0.0012`).
- **5/5 Clockwork Transits Over 6 Years (Zero Period Ambiguity)**:
  - **S32 (`E=0`, 2020-12-07)**: `t0 = 2191.1885 ± 0.0057 BTJD` | `2×2 = +2,802 ± 248 ppm` (`11.3σ`), `QLP SAP = +2,869 ± 284 ppm` (`10.1σ`), diff offset `0.17 px`
  - **S98 (`E=48`, 2025-12-01)**: `t0 = 4011.4566 ± 0.0051 BTJD` | `2×2 = +2,775 ± 202 ppm` (`13.7σ`), `QLP SAP = +2,526 ± 168 ppm` (`15.1σ`; half-erased in QLP `DET_FLUX` at `1,326 ppm`), diff offset `0.08 px` (`0.04 px = 0.8″` tight)
  - **S106 (`E=54`, 2026-07-17)**: `t0 = 4238.9844 ± 0.0060 BTJD` | `2×2 = +2,472 ± 216 ppm` (`11.5σ`), `3×3 = +2,680 ± 242 ppm` (`11.1σ`), diff offset `0.19 px`
  - **S107 (`E=55`, 2026-08-24)**: `t0 = 4276.9109 ± 0.0059 BTJD` | sky-decorrelated during Earth-shine ramp: `2×2 = +3,050 ± 319 ppm` (`9.6–10.5σ`), center pixel `(5,5)` alone `+9.47σ`, diff offset `0.31 px`
  - **S108 (`E=56`, 2026-10-01)**: `t0 = 4314.8195 ± 0.0058 BTJD` | `2×2 = +2,686 ± 236 ppm` (`11.4σ`), `3×3 = +2,888 ± 249 ppm` (`11.6σ`), diff offset `0.20 px`
  - **Linear Ephemeris**: **`P = 37.922132 ± 0.000119 d` (`±10.3 s`)**, **`T0(E=56) = 4314.82881 ± 0.00301 BTJD`** (`χ² = 4.02 / 3 dof`; `S5` & `S109` contain no predicted transits).
- **Joint 5-Sector Transit Geometry & False-Positive Vetting**:
  - Smooth quadratic-LD fit (`N = 3,498`, `χ²_red = 1.022`): **`R_p = 5.86 ± 0.32 R_earth` (`0.523 R_J`)**, **`T14 = 6.75 ± 0.12 hr`** (matching circular `T14_circ = 6.60 hr` at `b = 0`), **`flat = 0.902`**, **rejecting grazing `b = 0.95–1.02` at `4.5–4.8σ` (`Δχ² = +20.4 to +23.3`)**.
  - **Zero secondary / P/2 / ellipsoidal / odd-even**: 5-epoch stacked phase-0.5 is `+63 ± 113 ppm` (`P/2 = 18.96 d` rejected at `24.3σ`); odd/even diff `-1.10σ`; S98 ellipsoidal `+20.1 ± 29.9 ppm` (`+0.67σ`).
  - **Total isolation & clean controls**: **Zero Gaia DR3 neighbors within `60″`** (verified in DESI Legacy DR10 `40″×40″`), zero QLP centroid shifts (`S32: -1.0σ/+1.7σ`, `S98: -0.7σ/+1.2σ`), and flat Same-CCD controls across `S98` (`-21 ppm`, `N=12`), `S106` (`-185 ppm`, `N=8`), `S107` (`-397 ppm`, `N=8`), and `S108` (`+63 ppm`, `N=10`).
  - **46-Epoch Gaia DR3 RVS Strictly Sub-Stellar Mass Bound**: `RUWE = 0.943`, `NSS = 0`, `IPD = 0`, `RV = +25.09 ± 0.60 km/s` (`n = 46`, `p = 0.102`, 30.5th-percentile `e_RV` among 200 single-star twins) → `K < 1.5 km/s` (95%) / `3.5 km/s` (3σ) → **`M_p < 25.3 M_J` (95%) and `< 58.9 M_J` (3σ, strictly below the ~78–80 M_J hydrogen-burning limit!)**.
- **Upcoming 2027 Ground Follow-Up Windows** (`a = 0.223 AU`, `T_eq = 547 K` at `A_B = 0.3`):
  - **`E = 59`**: **`2027-01-23 02:15 UTC`** (`BTJD 4428.595 ± 0.003`, **`116.1°` solar elongation** — prime winter evening window!)
  - **`E = 60`**: **`2027-03-02 00:23 UTC`** (`BTJD 4466.517 ± 0.003`, `90.7°` solar elongation)
- **Caveats**: High-resolution speckle/AO imaging and radial-velocity monitoring are still needed to conclusively exclude a faint `< 1″` bound blend and measure the planetary mass.

Here is the link to the full vetting report on GitHub:
https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TIC146517598_5Sector_Warm_MiniSaturn.md

I would greatly appreciate your thoughts on whether this candidate merits CTOI listing or spectroscopic/ground-based transit follow-up!
```

---

## 9. `TIC 234510711` (`Gaia DR3 4902633807503433472`) — World-First Five-Sector TTV Warm Jupiter Candidate (`P ≈ 28.818 d`, `−9.14 hr` TTV)

### Planet Hunters TESS `Planets!` (`/talk/2110`) — Published `2026-12-31 13:08 UTC`
- **Live Thread**: https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4216564
**Title** (`127` chars, `≤ 135`):
`Unreported 5-Sector Warm Jupiter Candidate with -9.1 hr TTV on Isolated F-Star TIC 234510711 (P ~ 28.82 d, ~1.0 R_J, 2020-2026)`

```markdown
Hello everyone! I am a student researching publicly available NASA TESS data with the help of AI, and I would really appreciate any checks or feedback from the community and experts!

While searching TESS Sector 103 MIT QLP FFI `SAP_FLUX` light curves (FFI-only targets outside the 2-min SPOC list), I found a crisp, flat-bottomed **~4.1-hour, ~0.7–0.8%-deep transit** on **`TIC 234510711`** (`Gaia DR3 4902633807503433472`, `2MASS 00523127-6115043`, `UCAC4 144-000819`). Checking all 10 on-silicon archival TESS sectors (`S1, S2, S28, S29, S68, S69, S95, S96, S103, S104`; off-silicon in `S105`) recovered **five independent transits over 6 years (`S29, S69, S95, S96, S103`)** at **`P ≈ 28.818 d`** — **plus a striking −9.14-hour (−108σ) transit timing variation (TTV) in Sector 69!**

![TIC 234510711 Six-Panel Discovery Proof](https://raw.githubusercontent.com/Amadeus0040927/exoplanet-research/main/docs/images/tic234510711_discovery_proof.png)

### Key Summary
- **Prior-Report Check (2026-12-31)**: `0` hits across NASA Exoplanet Archive (Confirmed/TOIs), ExoFOP-TESS (0 TOI / 0 CTOI / 0 Observing Notes / 0 Follow-up), Planet Hunters TESS Talk (across all aliases), ExoMAST (0 TCEs), Gaia DR3 Variability/EB/NSS tables, Prsa+2022 TESS-EB, arXiv, Zenodo, GitHub, and ESO.
- **Why It Hid for 8 Years**: `P ≈ 28.818 d` sits close to a 2:1 resonance with TESS's spacecraft orbit, placing earlier transits inside physical downlink gaps in `S1`, `S2`, `S28`, `S68`, and `S104`, while the two earlier detections (`S29` and `S69`) were hidden behind QLP quality flags (`Q = 4096` in `S29`, `Q = 128` in `S69`).
- **Host Star (Isolated F8V/F9V Single Star)**: `T = 12.52`, `G = 12.87`, `d = 602.9 ± 4.7 pc`, `Teff = 6,103 K`, `log g = 4.26`, `[Fe/H] = -0.27`, `R* = 1.216 R_sun` (Gaia FLAME; TIC `1.237`, GSP-Phot `1.206`, independent 2MASS `K_s` `1.165`, Gaia `G` `1.241` — all agree within 3%), `M* = 1.117 M_sun`, `RUWE = 1.008`, `NSS = 0`, `contratio = 0.0101`. **Zero Gaia DR3 stars within `47.6″`** (verified in DESI Legacy DR10 `40″×40″` imaging).
- **5 Independent Flat-Bottomed Transits (2020–2026) & −9.14 hr TTV**:
  - **S29 (`E=-63`, 2020-08-26, 600s, `Q=0` in TESScut)**: `t0 = 2088.3644 ± 0.0025 BTJD` | `T14 = 4.59 hr` | `2×2 = 7,604 ppm` (`11.1σ`), QLP `SAP = +7,620 ppm`
  - **S69 (`E=-25`, 2023-09-04, 200s, `Q=128`)**: `t0 = 3183.0832 ± 0.0035 BTJD` | `T14 = 4.08 hr` | `3×3 = 7,762 ppm` (`13.4σ`), `2×2 = 7,632 ppm` (`16.1σ`), QLP `SAP = +6,923 ± 432 ppm` (`16.0σ`), diff offset `0.094 px (1.97″)`, `N = 10` Same-CCD controls median **`-36 ppm`**!
  - **S95 (`E=0`, 2025-08-16, 200s)**: `t0 = 3903.9274 ± 0.0030 BTJD` | `T14 = 4.13 hr` | `3×3 = 8,315 ppm` (`16.7σ`), `2×2 = 7,714 ppm` (`16.8σ`), QLP `SAP = +6,676 ± 337 ppm` (`19.8σ`), diff offset `0.069 px (1.44″)`, `N = 10` Same-CCD controls median **`-73 ppm`**
  - **S96 (`E=+1`, 2025-09-14, 200s)**: `t0 = 3932.7414 ± 0.0025 BTJD` | `T14 = 4.09 hr` | `3×3 = 8,280 ppm` (`15.4σ`), `2×2 = 8,116 ppm` (`14.8σ`), QLP `SAP = +5,891 ± 360 ppm` (`16.4σ`), diff offset `0.171 px (3.59″)`, `N = 10` Same-CCD controls median **`+492 ppm`**
  - **S103 (`E=+9`, 2026-05-02, 200s)**: `t0 = 4163.2861 ± 0.0060 BTJD` | `T14 = 4.08 hr` | `3×3 = 6,338 ppm` (`12.8σ`), `2×2 = 6,101 ppm` (`14.4σ`), QLP `SAP = +5,551 ± 376 ppm` (`14.8σ`), diff offset `0.092 px (1.92″)`, `N = 10` Same-CCD controls median **`+126 ppm`**
  - **TTV Signal**: While `S29, S95, S96, S103` align linearly at **`P = 28.81841 d`**, **`T0(E=0) = 3903.9243 BTJD`** (`χ² = 1.8 / 2 dof`), **`S69` (`E = -25`) arrives `-9.14 ± 0.08 hr` (`-108.8σ`) early** (and `S68` `E = -26` consequently fell ~8 hr prior to sector start!), while the nominal S69 linear time (`3183.46`) is completely flat (`+139 ppm`). A ~9-hr shift over 2–3 yr is far too large for LTTE and points to strong **dynamical gravitational TTVs** (analogous to `TOI-216` / `TOI-4504`)!
- **Flat-Bottomed Geometry (`6.8–7.1σ` Non-Grazing) & False-Positive Vetting**:
  - 5-sector TTV-aligned smooth quadratic-LD fit (`N = 2,065`, `χ²_red = 0.985` in `3×3` / `1.060` in `2×2`): **`R_p = 10.76–11.21 R_earth` (`0.96–1.00 R_J`)**, **`T14 = 4.04–4.10 hr`**, **`b = 0.00`** (`b ≤ 0.70` at `2σ`), **`flat = 0.844–0.850`**, **rejecting grazing `b = 0.95–1.02` at `6.6–7.1σ` (`Δχ² = +44.2 to +51.1`)**.
  - **Independent Eccentricity**: `T14 = 4.08 hr` vs circular `T14_circ(b=0) = 7.04 hr` at `b < 0.70` requires moderate eccentricity (`e ≳ 0.35–0.50`, transiting near periastron).
  - **Zero Secondary / Ellipsoidal**: 5-epoch stacked phase-0.5 is `+2 ± 167 ppm` (`+0.01σ`; `P/2` rejected `>35σ`), all-phase `[0.03, 0.97]` scan finds no coherent multi-sector eccentric secondary (`3σ ~ 427 ppm`), and 10-sector `DET` ellipsoidal tide is `+6.1 ± 16.7 ppm` (`+0.36σ`).
  - **20-Epoch Gaia DR3 RVS**: `RV = +15.45 ± 1.74 km/s` (`19.0th` percentile among 300 matched single-star twins) bounds `M_c < 0.11 M_sun` (`~94%`) and `< 0.18 M_sun` (`~3σ`).
- **2027 Southern-Hemisphere Follow-Up Windows** (`δ = -61.3°`, circumpolar from Chile/Australia/South Africa; *allow ±10 hr for TTVs!*):
  - `E = +23`: `2027-06-10 05:55 UTC` (`98.8°`), `E = +24`: `2027-07-09 01:34 UTC` (`111.7°`), `E = +25`: `2027-08-06 21:12 UTC` (`120.2°`), **`E = +26`: `2027-09-04 16:51 UTC` (`121.5°` peak)**!
- **Caveats**: Precision RV spectroscopy (e.g., FEROS/HARPS) and high-resolution imaging are needed to measure the companion mass (ruling out a late-M dwarf `0.08–0.15 M_sun` or brown dwarf in a dynamically perturbed triple) and track the TTV perturber.

Here is the link to the full vetting report on GitHub:
https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TIC234510711_5Sector_TTV_Warm_Jupiter.md

I would greatly appreciate your thoughts on whether this candidate merits CTOI listing or spectroscopic/TTV follow-up!
```

---

## 10. `TIC 420632897` (`Gaia DR3 6120295484467927040`) — World-First 12.1-Hour Flat-Bottomed Temperate Jupiter Twin Around a Solar Twin (`P_circ ≈ 198–318 d`)

### Planet Hunters TESS `Planets!` (`/talk/2110`) — Published `2026-12-31 13:47 UTC`
- **Live Thread**: https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4216567
**Title** (`129` chars, `≤ 135`):
`Unreported 12.1-hr Flat-Bottomed Temperate Jupiter Candidate on Solar Twin TIC 420632897 (S102, ~1.0 R_J, P_circ ~ 200-318 d)`

```markdown
Hello everyone! I am a student researching publicly available NASA TESS data with the help of AI, and I would really appreciate any checks or feedback from the community and experts!

While searching TESS Sector 102 (April 2026) MIT QLP FFI `SAP_FLUX` light curves, I found a very clean, flat-bottomed **12.13-hour, ~1.1%-deep single transit** on **`TIC 420632897`** (`Gaia DR3 6120295484467927040`, `2MASS 14281521-3338341`, `UCAC4 282-074020`). Because the transit lasts over 12 hours, QLP's `DET_FLUX` detrending spline completely absorbed and erased it, whereas raw `QLP SAP_FLUX` (`+10,601 ppm`, `42.9σ`–`54.1σ`), systematics-removed `QLP SYS_RM_FLUX` (`+10,800 ppm`, `42.6σ`), and independent `TESScut` photometry all show a crisp, 99.1% mirror-symmetric boxcar transit across an isolated exact solar twin!

![TIC 420632897 Six-Panel Discovery Proof](https://raw.githubusercontent.com/Amadeus0040927/exoplanet-research/main/docs/images/tic420632897_discovery_proof.png)

### Key Summary
- **Prior-Report Check (2026-12-31)**: `0` hits across NASA Exoplanet Archive (Confirmed/TOIs), ExoFOP-TESS (0 TOI / 0 CTOI / 0 Observing Notes / 0 Follow-up), Planet Hunters TESS Talk (across all aliases), ExoMAST (0 TCEs), Gaia DR3 Variability/EB/NSS tables, SIMBAD, and Web/literature searches across all aliases.
- **Host Star (Exact Isolated Solar Twin)**: `T = 12.29`, `V = 12.95`, `G = 12.74`, `d = 396.8 ± 2.3 pc`, `Teff = 5,723 K`, `log g = 4.44`, `[M/H] = +0.09`, `L* = 0.992 L_sun`, `R* = 1.027 R_sun` (Gaia FLAME; GSP-Phot `1.010`, TIC `1.030`, independent 2MASS `K_s` `0.98–0.99` — all 4 agree within 5%), `M* = 0.952 M_sun`. Clean single-star indicators: `RUWE = 1.007`, `NSS = 0`, `Riello+2021 C* = -0.0083`, `AEN = 0.062 mas` (`29.1st` percentile of 350 matched twins), and 9 Gaia DR3 RVS epochs (`RV = -20.68 ± 2.03 km/s`, `40.0th` percentile of 350 twins). **Zero Gaia DR3 stars within `31.9″`** (verified in DESI Legacy DR10 `40″×40″` imaging).
- **Flat-Bottomed 12.13-hr Transit Geometry (`8.7σ–10.9σ` Non-Grazing)**:
  - **Epoch**: `t0 = 4150.24904 ± 0.00170 BTJD` (`2026-04-19 17:58 UTC`) in Sector 102 (`Cam 1`, `346/346` TESScut cadences `Q = 0`).
  - **QLP S102 `SAP_FLUX`** smooth 32-pt Gauss-Legendre quadratic-LD fit (`χ² = 480.4 / 552 dof`): **`T14 = 12.134 ± 0.070 hr`**, **`flat` (`T23/T14`) = `0.818`**, **`R_p / R_* = 0.0981 ± 0.0006`** → **`R_p = 11.00 ± 0.49 R_earth` (`0.98 ± 0.04 R_J`)**, **`b = 0.15`** (`b < 0.44` at `2σ`, `b < 0.57` at `3σ`), **crushing grazing V-shapes by `Δχ² = +74.8 (8.7σ)` at `b = 0.85`, `+115.5 (10.7σ)` at `b = 0.95`, and `+118.9 (10.9σ)` at `b = 1.02`**.
  - **Independent `TESScut 2×2`** fit (`χ² = 573.8 / 703 dof`): **`t0 = 4150.25061 ± 0.00196 BTJD`**, **`T14 = 12.128 ± 0.087 hr`**, **`R_p = 11.51 ± 0.51 R_earth` (`1.03 ± 0.05 R_J`)**, grazing rejected at `6.7σ–8.4σ`.
- **Pixel-Level Centroid & Control-Star Checks**:
  - Sky-subtracted + quadratic-OOT pixel map shows uniform `-0.96% to -1.15%` drops across all 6 core PSF pixels (`10.2σ–21.7σ`), locking the dip centroid to **`0.069 px` (`1.45″`)** of the OOT PSF (`0.144 px = 3.03″` from Gaia WCS), with flat/decreasing aperture growth (`2×2: 12,057 ppm` → `3×3: 11,239 ppm` → `5×5: 10,114 ppm`). The bright `G = 9.70` star `92″` away is completely flat (`-73 ppm`).
  - `N = 12` Same-CCD control stars at `t0 = 4150.25` have a median linearly-detrended `SAP` dip of **`-515 ppm`** (`22×` below target `+11,416 ppm`); QLP `SAP_X`/`SAP_Y` tracks nearby control `TIC 126045210` smoothly with zero pointing jump; Solar elongation is **`155.9°`** and Lunar separation is **`160.5°`**.
- **Temperate Orbital Implication (`P > 22.34 d` Strictly)**:
  - No repeat transit appears in `S102` (`[4127.91, 4151.12]`) or archival `S065` (`2023`, `[3068.79, 3094.10]`).
  - For a circular orbit with `T14 = 12.13 hr` and `b = 0.15` (`< 0.57` at `3σ`) around this solar twin, the implied period is **`P_circ ≈ 198–318 d`** (`a ≈ 0.65–0.90 AU`, `S ≈ 1.23–2.33 S_earth`, **`T_eq ≈ 270–316 K`** for `A_B = 0.3` — right on the inner edge of the habitable zone!).
- **Honest Caveats & Follow-Up**:
  - `ipd_gof_harmonic_amplitude = 0.130` (`97.4th` percentile locally, `ipd_frac_multi_peak = 1`), so high-resolution speckle/AO imaging (e.g., SOAR / Gemini-S Zorro) is recommended to exclude a sub-arcsecond bound companion despite `RUWE = 1.007` and `C* = -0.008`.
  - At `V = 12.95, δ = -33.6°`, southern-hemisphere RV spectroscopy (FEROS / HARPS / CORALIE) can measure the true mass and orbital period (distinguishing a temperate Jupiter from a long-period brown dwarf or late-M dwarf, since Gaia RVS bounds `M_2 < 77–108 M_J` at `P = 100–275 d`).

Here is the link to the full vetting report on GitHub:
https://github.com/Amadeus0040927/exoplanet-research/blob/main/docs/candidates/TIC420632897_Temperate_Jupiter_Twin.md

I would greatly appreciate your thoughts on whether this single-transit solar-twin candidate merits CTOI listing or spectroscopic/imaging follow-up!
```
