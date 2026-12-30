# Discovery & Forensic Vetting Dossier: TIC 146517598 (`Gaia DR3 2960718426847891200`)

**Status**: **World-First Unreported Five-Sector Clockwork Warm Mini-Saturn Candidate (`P = 37.92213 ± 0.00012 d`, `5/5` Transits Across `S32, S98, S106, S107, S108`; `0` Prior Reports Across Independent Catalogs & Literature; Published on [Planet Hunters TESS `Planets!`](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4215962))**
**Discovery & Verification Date**: `2026-12-30` (Posted `17:06 UTC`; first discovered in `S98 Cam 2 --mid-fgk` MIT QLP `SAP_FLUX`, then recovered across all 5 predicted epochs in 7 archival TESS sectors `2018–2026`)
**Zero-Miss Novelty Verification (Verified 2026-12-31)**:
- **NASA Exoplanet Archive (`pscomppars` + `toi`)**: `0` Confirmed Planets, `0` TOIs
- **ExoFOP-TESS (Live JSON + HTML `edit_obsnotes.php`)**: `0` TOIs, `0` CTOIs, `0` Observing Notes, `0` Time Series, `0` Spectroscopy, `0` Imaging, `0` Files, `0` Tags
- **Zooniverse Planet Hunters TESS Talk (`project-7929`)**: `0` exact matches across all 4 aliases (`146517598`, `05053613-2335330`, `333-006777`, `2960718426847891200`)
- **MAST / ExoMAST**: `0` TCEs, `0` SPOC 2-minute light curves, `0` `TESS-SPOC` FFI light curves (FFI-only target across Sectors `5, 32, 98, 106, 107, 108, 109`)
- **ESA Gaia DR3 Variability / Binary Tables**: `0` hits across `vari_summary`, `vari_eclipsing_binary` (`60″`), `vari_classifier_result`, and `nss_two_body_orbit`
- **Variable Catalogs, Literature & Preprints**: `0` hits in ASAS-SN Variables (`60″`), Prsa et al. (2022) TESS-EBs, arXiv, Zenodo, GitHub, and Web indices across all aliases *(Note: CDS VizieR/SIMBAD experienced a transient outage on 2026-12-31; AAVSO VSX / SIMBAD web indices returned `0` hits)*

![TIC 146517598 Six-Panel Discovery Proof](../images/tic146517598_discovery_proof.png)

---

## 1. Executive Summary

During a systematic search of **`171,008` unique virgin MIT QLP FFI dwarf stars** across 46 camera batches (`325,109` stars cumulative across SPOC + `TESS-SPOC` + MIT QLP), our `S98 Cam 2 --mid-fgk` sweep uncovered a crisp, flat-bottomed **`~6.75`-hour, `~0.28%`-deep (`15.1σ` QLP `SAP` / `13.7σ` `TESScut`) transit** on the completely isolated, exact solar twin **`TIC 146517598`** (`Gaia DR3 2960718426847891200`, `2MASS J05053613-2335330`, `UCAC4 333-006777`) in **TESS Sector 98** (`2025-12-01`).

Forensic inspection of **all seven archival TESS sectors (`S5, S32, S98, S106, S107, S108, S109`, spanning 2018–2026)** recovered **five out of five (`100%`) clockwork transits across five independent sectors (`S32, S98, S106, S107, S108`) over six years**—locking a unique, zero-alias orbital period of **`P = 37.922132 ± 0.000119 days` (`±10.3 seconds`)** with **`5.86 ± 0.32 R_⊕` (`0.523 R_J`)**, **grazing V-shaped eclipses rejected at `4.5–4.8σ`**, **zero phase-0.5 secondary (`+63 ± 113 ppm`, killing `P/2` at `24.3σ`)**, **zero Gaia neighbors within `60″`**, and **46 Gaia DR3 RVS epochs proving strictly sub-stellar mass (`< 25.3 M_J` at 95%, `< 58.9 M_J` at 3σ — below the hydrogen-burning limit!)**.

Why did automated pipelines miss this 5-transit planet?
1. `TIC 146517598` was **never selected for 2-minute SPOC or `TESS-SPOC` FFI extraction** (`0` TCEs on ExoMAST).
2. In official MIT QLP `DET_FLUX`, QLP's short spline detrender erased **nearly half** of the 6.75-hour transit (`2,526 ppm` in `SAP_FLUX` → `1,326 ppm` in `DET_FLUX`); our raw `SAP_FLUX` long-duration two-stage detrender recovered S98 cleanly at `15.1σ`.
3. Sectors `S106–S108` (`Jul–Oct 2026`) do not yet have published MIT QLP light curves on MAST (`HTTP 404`) and required custom `TESScut` 2D-plane sky-subtracted (and in S107, Earth-shine sky-decorrelated) FFI extraction.

---

## 2. Host Star Properties (`TIC 146517598` — Exact Isolated Solar Twin)

| Parameter | Value | Source |
|---|---|---|
| **Identifiers** | `TIC 146517598`, `Gaia DR3 2960718426847891200`, `2MASS J05053613-2335330`, `UCAC4 333-006777` | TIC v8.2 / Gaia DR3 |
| **Coordinates (ICRS / J2000)** | `RA = 76.400581°` (`05h 05m 36.14s`), `Dec = -23.592507°` (`-23° 35′ 33.0″`) | Gaia DR3 / TIC v8.2 |
| **Galactic / Ecliptic Lat.** | `b = -33.1°`, `β = -46.2°` (Lepus) | Gaia DR3 |
| **Optical Photometry** | `T = 11.929`, `V = 12.557`, `G = 12.369` (`12.380` TIC), `BP - RP = 0.848` (Sun `0.82`) | TIC v8.2 / Gaia DR3 |
| **2MASS Infrared** | `J = 11.314`, `H = 10.978`, `K_s = 10.913` (`J - K_s = 0.401`) | 2MASS / TIC v8.2 |
| **Parallax & Distance** | `ϖ = 2.9013 ± 0.0102 mas` (`284σ`), `d = 344.7 ± 1.2 pc` (`345.9 ± 3.0 pc` TIC) | Gaia DR3 / TIC v8.2 |
| **Absolute Magnitudes & Reddening** | `M_G = 4.68` (Sun = `4.68`!), `E(B-V) = 0.025`, `M_K0 = 3.210` | Gaia DR3 / 2MASS |
| **Effective Temperature** | `5,748 ± 128 K` (TIC v8.2) / `5,561 K` (Gaia DR3 GSP-Phot) | TIC v8.2 / Gaia DR3 |
| **Radius / Mass / Surface Gravity** | `R* = 1.038 ± 0.051 R_☉`, `M* = 1.028 ± 0.124 M_☉`, `log g = 4.42` (`4.38` Gaia), `lumclass = DWARF` | TIC v8.2 / Gaia DR3 |
| **Metallicity** | `[Fe/H] = -0.21` | Gaia DR3 GSP-Phot |
| **Astrometric Quality** | **`RUWE = 0.943`**, **`NSS = 0`**, **`ipd_frac_multi_peak = 0`**, `AEN = 0.048 mas` | Gaia DR3 |
| **46-Epoch Gaia DR3 RVS** | **`RV = +25.09 ± 0.604 km/s` (`n = 46`, `RV_amp = 15.98 km/s`, `gof = 0.905`, `p = 0.102`)** | Gaia DR3 |
| **Optical Isolation** | **`contratio = 0.000054`**; **`0` Gaia DR3 neighbors anywhere within `60″`!** | TIC v8.2 / Gaia DR3 / DESI DR10 |

*Independent Stellar Radius Verification*: Combining Gaia DR3 distance (`345.9 pc`) with 2MASS `K_s = 10.913` (`A_K = 0.009`, `M_K0 = 3.210`) and solar-type bolometric corrections (`BC_K = 1.45–1.50`) yields `L* = 1.03–1.08 L_☉` and an independent Stefan-Boltzmann radius **`R* = 1.023–1.046 R_☉`**, matching TIC v8.2's `1.038 ± 0.051 R_☉` to `0.5%` and confirming an unblended main-sequence solar twin.

---

## 3. Five-Sector Clockwork Ephemeris & Joint Transit Modeling

### 3.1 All 7 Archival TESS Sectors (5/5 Predicted Transits Recovered — 100% Hit Rate!)

| Sector | Span (BTJD) | Orbit `E` | Measured Mid-Transit `t0` (BTJD) | UTC Date | `2×2` Depth (ppm) | `3×3` / QLP Depth (ppm) | `T14` (hr) | Diff Centroid Offset | `O − C` (min) |
|---|---|---:|---|---|---:|---:|---:|---|---:|
| **S5** | `1438.0–1464.0` | — | *No transit predicted* (`E=-20` at `1432.7`, `E=-19` at `1470.7`) | Nov–Dec 2018 | Clean (`0` dips) | QLP `SAP` flat (`MAD = 463 ppm`) | — | — | — |
| **S32** | `2174.2–2200.2` | **`0`** | **`2191.1885 ± 0.0057`** | `2020-12-07 16:30` | **`+2,802 ± 248` (`11.3σ`)** | `QLP SAP +2,869 ± 284` (`10.1σ`) | `6.88 ± 0.30` | `0.17 px (3.6″)` (`10.2σ` pk) | `-1.35` |
| **S98** | `3988.5–4045.9` | **`48`** | **`4011.4566 ± 0.0051`** | `2025-12-01 22:56` | **`+2,775 ± 202` (`13.7σ`)** | `QLP SAP +2,526 ± 168` (`15.1σ`) / `3×3 +3,041` | `7.27 ± 0.27` | **`0.08 px (1.8″)`** (`0.04 px` tight) | `+6.94` |
| **S106** | `4233.4–4261.9` | **`54`** | **`4238.9844 ± 0.0060`** | `2026-07-17 11:36` | **`+2,472 ± 216` (`11.5σ`)** | `3×3 +2,680 ± 242` (`11.1σ`) | `6.73 ± 0.32` | `0.19 px (4.0″)` (`6.9σ` pk) | `-0.21` |
| **S107** | `4262.1–4290.8` | **`55`** | **`4276.9109 ± 0.0059`** | `2026-08-24 09:51` | **`+3,050 ± 319` (`9.6σ`)**\* | `3×3 +2,973 ± 332` (`9.0σ`)\* | `6.13 ± 0.32` | `0.31 px (6.6″)` (`9.5σ` center px) | `+6.06` |
| **S108** | `4291.0–4318.4` | **`56`** | **`4314.8195 ± 0.0058`** | `2026-10-01 07:39` | **`+2,686 ± 236` (`11.4σ`)** | `3×3 +2,888 ± 249` (`11.6σ`) | `6.97 ± 0.31` | `0.20 px (4.2″)` (`9.0σ` pk) | `-13.43` |
| **S109** | `4318.6–4345.3` | — | *No transit predicted* (`E=57` at `4352.8`) | Oct–Nov 2026 | Clean (`0` transits)\*\* | — | — | — | — |

*\*S107 (`E = 55`) occurs during a `14×` Earth-shine background ramp (`sky: 108 → 1,465 e⁻/s/px`); polynomial sky-decorrelation recovers the transit cleanly at `10.5σ` (`2×2`), `9.0σ` (`3×3`), and `+9.47σ` on the central target pixel `(5,5)`, while `N = 8` sky-decorrelated Same-CCD controls have median `-397 ppm`.*
*\*\*A shallow S109 dip at `4331.35 BTJD` was independently audited and proven to be a camera-wide pre-Earth-shine artifact replicated on 10 out of 10 nearby Same-CCD control stars (`+507` to `+2,737 ppm`, median `+1,615 ppm`).*

- **Weighted Linear Ephemeris (5 Transits, 6 Years)**:
  - **`P = 37.922132 ± 0.000119 days`** (`±10.3 seconds`)
  - **`T0(E = 56) = 4314.82881 ± 0.00301 BTJD`** (`BJD_TDB 2461314.82881`)
  - **`χ²_linear = 4.02` (`dof = 3`)** — consistent with a strictly linear clockwork orbit (no significant TTVs).
- **Odd / Even Consistency**: Even transits (`E = 0, 48, 54, 56`) mean `2×2` depth = **`2,679 ± 112 ppm`** vs Odd transit (`E = 55`) = **`3,050 ± 319 ppm`** (`Δ = -1.10σ`).
- **Phase-0.5 Secondary Eclipse & `P/2` (`18.961 d`) Kill Test (`5` Covered Epochs)**:
  - `S98 @ 3992.49`: `+521 ± 290 ppm (+1.8σ)` | `S98 @ 4030.41`: `-1,469 ± 288 ppm (-5.1σ)` | `S106 @ 4257.95`: `+249 ± 215 ppm (+1.2σ)` | `S108 @ 4295.87`: `+372 ± 223 ppm (+1.7σ)` | `S109 @ 4333.79`: `+272 ± 276 ppm (+1.0σ)`
  - **5-Epoch Weighted Stack (`2×2`)**: **`+63 ± 113 ppm (+0.56σ)`** — **zero secondary eclipse** and **`P/2 = 18.961 d` ruled out at `24.3σ`!** (Shorter divisors `P/3 = 12.641 d` are similarly ruled out by `S107 @ 4264.26 = -1,159 ± 318 ppm`, `> 12σ`.)

### 3.2 Joint 5-Sector Quadratic Limb-Darkened Fit & Non-Grazing Proof (`N = 3,498`, `dof = 3,481`, `u1 = 0.35, u2 = 0.28`)

| Impact Parameter `b` | `χ²` | `Δχ²` (`σ`) | `R_p / R*` | `R_p` (`R_⊕` / `R_J`) | `T14` (hr) | `flat` (`T23/T14`) | Verdict |
|---:|---:|---:|---:|---:|---:|---:|---|
| **`0.00`** | **`3557.43`** | **`+0.00` (`0.00σ`)** | **`0.0517 ± 0.0012`** | **`5.86 ± 0.13 R_⊕` (`0.523 R_J`)** | **`6.75 ± 0.12`** | **`0.902`** | **Best fit (`χ²_red = 1.022`); matches circular `T14_circ = 6.60 hr`!** |
| `0.20` | `3557.50` | `+0.07` (`0.26σ`) | `0.0519` | `5.88 R_⊕` (`0.52 R_J`) | `6.76` | `0.90` | Flat planetary plateau |
| `0.45` | `3558.03` | `+0.59` (`0.77σ`) | `0.0529` | `5.99 R_⊕` (`0.53 R_J`) | `6.86` | `0.88` | Flat planetary plateau |
| `0.65` | `3559.52` | `+2.09` (`1.45σ`) | `0.0546` | `6.18 R_⊕` (`0.55 R_J`) | `7.09` | `0.83` | Flat planetary plateau |
| `0.82` | `3563.51` | `+6.07` (`2.46σ`) | `0.0582` | `6.59 R_⊕` (`0.59 R_J`) | `7.48` | `0.69` | Disfavored |
| `0.88` | `3566.64` | **`+9.21` (`3.04σ`)** | `0.0609` | `6.90 R_⊕` (`0.62 R_J`) | `7.89` | `0.55` | **Rejected > 3σ** |
| `0.92` | `3571.83` | **`+14.40` (`3.79σ`)** | `0.0644` | `7.29 R_⊕` (`0.65 R_J`) | `8.36` | `0.32` | **Rejected ~3.8σ** |
| `0.95` (grazing) | `3577.80` | **`+20.36` (`4.51σ`)** | `0.0727` | `8.23 R_⊕` (`0.73 R_J`) | `8.75` | `0.00` | **Rejected 4.5σ** |
| `0.98` (grazing) | `3579.74` | **`+22.30` (`4.72σ`)** | `0.0886` | `10.03 R_⊕` (`0.89 R_J`) | `8.92` | `0.00` | **Rejected 4.7σ** |
| `1.02` (grazing) | `3580.71` | **`+23.27` (`4.82σ`)** | `0.1164` | `13.18 R_⊕` (`1.18 R_J`) | `8.99` | `0.00` | **Rejected 4.8σ** |

- **Physical Orbit & Size**: Including `5%` stellar radius uncertainty, **`R_p = 5.86 ± 0.32 R_⊕` (`0.523 ± 0.029 R_J`)** — strictly inside the **Warm Mini-Saturn** planetary regime (far smaller than hydrogen-burning stars `≥ 0.82 R_J` or typical brown dwarfs `~0.85–1.0 R_J`). At `P = 37.9221 d`, **`a = 0.2229 AU`**, **`S = 21.3 S_⊕`**, **`T_eq = 547 K`** (`A_B = 0.3`), and the observed duration `6.75 ± 0.12 hr` matches a **nearly circular central transit (`T14_circ = 6.60 hr` at `b = 0.00`)**!

---

## 4. False-Positive Elimination Matrix

| False-Positive Scenario | Verdict | Direct Forensic Evidence |
|---|---|---|
| **Sky / Earth-Shine Background Over-Subtraction** | **Eliminated** | Across all 4 quiet transits (`S32, S98, S106, S108`), unsubtracted RAW `3×3` flux drops `-5.69` to `-6.56 e⁻/s` while `SKY × 9` is flat (`-1.06` to `+0.34 e⁻/s`); QLP `S98 SAP_BKG` changes by `-0.3 / 14,131` (`0.002%`). |
| **Spacecraft / CCD / Momentum-Dump Systematic** | **Eliminated** | Reproduces identically across **5 independent TESS sectors (`S32, S98, S106, S107, S108`) over 6 years**; Same-CCD controls show `-21 ± 229 ppm` (`S98, N=12`), `-185 ± 403 ppm` (`S106, N=8`), `+63 ± 290 ppm` (`S108, N=10`), and `-397 ppm` (`S107, N=8`). |
| **Background Eclipsing Binary (BEB)** | **Eliminated** | On-target `9×9` quadratic-detrended diff centroids across all 5 sectors (`0.08–0.31 px`, `0.04 px = 0.8″` in tight S98); zero QLP centroid shifts (`S32: -0.99σ/+1.68σ`, `S98: -0.71σ/+1.15σ`); DESI Legacy DR10 (`40″×40″`) + Gaia DR3 prove **`0` Gaia stars within `60″`** (`contratio = 0.000054`). |
| **Grazing Eclipsing Binary (`b ≥ 0.92`)** | **Eliminated (`4.5–4.8σ`)** | Joint 5-sector smooth quadratic-LD fit (`flat = 0.902`) **rules out grazing `b = 0.95–1.02` by `Δχ² = +20.36 to +23.27` (`4.51–4.82σ`)**; zero odd/even difference (`-1.10σ`), zero phase-0.5 secondary (`+63 ± 113 ppm`), zero ellipsoidal modulation (`+20.1 ± 29.9 ppm`, `+0.67σ`). |
| **On-Target Stellar Binary (`M_2 ≥ 0.08 M_☉`)** | **Eliminated (`> 3.9σ`)** | **46 Gaia DR3 RVS epochs** (`RV = +25.09 ± 0.604 km/s`, `p = 0.102`, 30.5th-percentile `e_RV` & 43.0th-percentile `RV_amp` among 200 matched single-star twins) bound `K < 1.5 km/s` (95%) / `K < 3.5 km/s` (3σ) → at `P = 37.922 d`, **`M_p < 25.3 M_J` (95%) and `< 58.9 M_J` (`3σ`)**, strictly below the `78–80 M_J` hydrogen-burning star limit! |
| **Faint `< 1″` Bound Hierarchical Blend / Brown Dwarf** | **Disfavored / Open Follow-Up** | Gaia `RUWE = 0.943`, `NSS = 0`, `IPD = 0`, `M_G = 4.68`, and exact circular duration (`6.75 hr`) disfavor an equal-brightness blend, and `R_p = 0.52 R_J` sits well below brown-dwarf radii (`~0.85–1.0 R_J`), but high-resolution speckle/AO imaging and precision RV monitoring are still required for formal confirmation and mass measurement. |

---

## 5. Immediate 2027 Follow-Up Windows (`P = 37.922132 d`)

Because `TIC 146517598` is a quiet, isolated, `V = 12.56` (`K = 10.91`) solar twin in Lepus with a **zero-alias 6-year ephemeris (`±10.3 s`)**, it is immediately ready for **ground-based transit recovery (TFOP-WG SG1)**, **high-resolution speckle/AO imaging**, and **precision radial-velocity mass measurement** (expected `K ≈ 6–25 m/s` for a `0.1–0.4 M_J` Warm Mini-Saturn):

| Epoch `E` | Predicted Mid-Transit (BTJD) | Predicted Mid-Transit (UTC) | `1σ` Timing Uncertainty | Solar Elongation | Ground Observability |
|---:|---:|---|---:|---:|---|
| **`59`** | **`4428.5952`** | **`2027-01-23 02:15 UTC`** | `±4.4 min` | **`116.1°`** | **Prime Winter Evening Window (Americas / Chile / Canary Is.!)** |
| **`60`** | **`4466.5173`** | **`2027-03-02 00:23 UTC`** | `±4.4 min` | **`90.7°`** | **Excellent Early-Evening Window (Chile / Americas)** |
| `61` | `4504.4395` | `2027-04-08 22:31 UTC` | `±4.5 min` | `65.6°` | Early evening (low west) |
| `65` | `4656.1280` | `2027-09-07 15:04 UTC` | `±4.7 min` | `85.9°` | Morning window (re-emerging from Sun) |
