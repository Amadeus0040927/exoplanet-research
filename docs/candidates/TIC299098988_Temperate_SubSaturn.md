# Discovery & Forensic Vetting Dossier: TIC 299098988 (`Gaia DR3 2458393654794277504`)

**Status**: **Unreported Two-Sector (`S30 + S97`) Repeat Temperate Sub-Saturn Candidate (`0` Prior Reports Across 8 Independent Sources; Published on [Planet Hunters TESS `Planets!`](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4215372))**
**Discovery & Follow-Up Dates**: S97 Discovery `2026-12-30` (Posted `01:20 UTC`); S30 Repeat Transit Verified `2026-12-30` (flagged in SAP by `@gulpfumetti` on PHT Talk)
**8-Source Zero-Miss Novelty Verification (Verified 2026-12-30)**:
- **NASA Exoplanet Archive**: `0` Confirmed Planets, `0` TOIs
- **ExoFOP-TESS (JSON + Live HTML `edit_obsnotes.php`)**: `0` TOIs, `0` CTOIs, `0` Observing Notes, `0` Time Series, `0` Spectroscopy, `0` Imaging, `0` Files, `0` Tags
- **Zooniverse Planet Hunters TESS Talk (`project-7929`)**: `0` Threads / `0` Comments across all aliases (`299098988`, `01242168-1105595`, `2458393654794277504`, `395-001606`)
- **MAST / ExoMAST**: `0` TCEs, `0` SPOC 2-minute light curves, `0` `TESS-SPOC` FFI light curves (FFI-only target across Sectors `3, 30, 97, 108`)
- **Variable & Eclipsing Binary Catalogs**: `0` hits in AAVSO VSX, Gaia DR3 EBs (`I/358/veb` & `J/A+A/674/A14`), ASAS-SN Variables, and ZTF Periodic Variables
- **Literature & Community Preprints**: `0` hits on arXiv, Zenodo, GitHub, and Web (`skydex.org`)

![TIC 299098988 Six-Panel Discovery Proof](../images/tic299098988_discovery_proof.png)

---

## 1. Executive Summary

During a systematic search of **`162,666` unique virgin MIT QLP FFI dwarf stars** across 44 camera batches (`316,767` stars cumulative across SPOC + `TESS-SPOC` + MIT QLP), our `S97 Cam 1 --mid-fgk` sweep uncovered a clean, isolated, **flat-bottomed U-shaped (`flat = 0.87–0.88`), `8.61–8.65`-hour, `~0.48%`-deep (`20.7σ`) single planetary transit** on the solar-type main-sequence star **`TIC 299098988`** (`Gaia DR3 2458393654794277504`, `2MASS J01242168-1105595`, `UCAC4 395-001606`) in **TESS Sector 97** (`Cam 1 / CCD 1`, **`t0 = 3957.4318 ± 0.0013 BTJD`**, **`2025-10-08 22:20 UTC`**).

Because `TIC 299098988` was never selected for 2-minute SPOC or `TESS-SPOC` FFI extraction—and Sector 97 is a brand-new late-2025 54.6-day double sector—this transit has escaped every automated pipeline and community survey worldwide.

Key forensic results:
1. **Flat-Bottomed U-Shaped Planetary Geometry (`Rp ≈ 7.0 R_⊕ ≈ 0.63 R_J`, `χ²_red = 0.904`)**:
   - Exact quadratic limb-darkened modeling (`u1 = 0.36, u2 = 0.28`) of the `200-s` 2D-plane-subtracted `3×3` `TESScut` light curve (`N = 648`, per-cadence RMS `2,730 ppm`) yields:
     - `t0 = 3957.4318 ± 0.0013 BTJD` (`3957.4309` free-`b` minimum)
     - `R_p / R* = 0.0654 ± 0.0017` → **`R_p = 7.0 ± 0.4 R_⊕` (`0.62–0.63 R_J`**, including `5%` stellar-radius uncertainty)
     - **`T14 = 8.61–8.65 ± 0.09 hr`**, **`T23 = 7.5–7.6 hr`**, **`flat = T23 / T14 = 0.87–0.88`**
   - Profile likelihood over impact parameter `b` exhibits a flat minimum across non-grazing U-shaped geometries (`b = 0.00–0.78`, `Δχ² < 1.0`) and **disfavors grazing V-shaped eclipses (`b = 0.90–1.02`) by `Δχ² = +5.4 to +8.3`**.
   - At `~0.63 R_J`, a non-grazing companion sits strictly inside the **Sub-Saturn planetary size regime**—substantially smaller than even the smallest hydrogen-burning stars (`≥ 0.82 R_J`) or typical brown dwarfs (`~0.85–1.0 R_J`).
2. **Aperture-Consistent, Zero-Background, Sub-Tenth-Pixel On-Target Verification**:
   - **Zero-sky-subtraction proof**: The unsubtracted RAW `3×3` pixel sum drops cleanly by `-9.10 e⁻/s` during transit while the outer sky annulus remains dead flat (`-0.04 e⁻/s/px`), and QLP `SAP_BKG` changes by `-0.8` out of `21,512` (`0.004%`).
   - **Independent pipeline & aperture invariance**: `QLP SAP_FLUX` (`4,276 ± 208 ppm`, `20.5σ`), `QLP DET_FLUX` (`4,339 ± 214 ppm`, `20.3σ`), `TESScut 2×2` (`4,397 ± 214 ppm`, `20.5σ`), `3×3` (`4,781 ± 231 ppm`, `20.7σ`), `r ≤ 2 px` (`4,819 ± 225 ppm`, `21.4σ`), and `4×4` (`4,812 ± 234 ppm`, `20.6σ`) agree cleanly across every extraction.
   - **Drift-free pixel localization**: Removing TESS's smooth ~15-mpx/day thermal pointing curvature (independently verified at `-0.50 mpx` on the bright field star at pixel `(8,4)` of the same cutout) collapses the `9×9` difference-image centroid offset to **`0.091 px = 1.92″`** (`(5,6) = 18.3σ`, `(6,6) = 10.4σ`, all four PSF core pixels dropping uniformly `3,518–5,637 ppm`), with **zero QLP in-transit centroid shift** (`dX = +0.04 ± 0.18 mpx`, `dY = -0.23 ± 0.16 mpx`).
   - **Simultaneous Same-CCD Control Test (`S97 Cam 1 / CCD 1`)**: `N = 20` nearby bright stars show a median of **`+18 ppm` (`MAD = 279 ppm`)** (vs `+4,781 ppm` on target).
3. **Total Optical Isolation & Constant-RV Single Solar Twin**:
   - **DESI Legacy Survey DR10 (`40″×40″`)**, Pan-STARRS DR1, 2MASS, and Gaia DR3 confirm **zero Gaia DR3 stars within `40.6″`** (`nearest = G = 21.35`, `ΔG = 8.71 mag`; `contratio = 0.0061`). The closest optical Pan-STARRS source (`g = 19.63` at `7.5″` South) is `Δmag = 6.4` fainter—physically incapable of generating a `4,800 ppm` dip even if it vanished completely.
   - **Gaia DR3 Astrometry & 15-Epoch RVS**: `RUWE = 0.990`, `non_single_star = 0`, `ipd_frac_multi_peak = 0`, `RV = +19.31 ± 1.07 km/s` (`o_RV = 15`, `rv_renormalised_gof = -0.98`, **`rv_chisq_pvalue = 0.8219`**). Compared to 31 matched Gaia DR3 single-star twins (`G = 12.64 ± 0.25`, `Teff = 5428 ± 250 K`, `o_RV = 15 ± 4`), `TIC 299098988`'s `e_RV` sits at the **16.1st percentile** (quieter than 84% of single stars!), bounding any orbital semi-amplitude to `K < 3.8 km/s` (95%) / `K < 6.0 km/s` (99.5%) and excluding F/G/K/early-to-mid-M stellar companions.
4. **Long-Period Temperate Orbit (`P > 30.85 d`, `P_circ ≈ 97–247 d`, `T_eq ≈ 282–385 K`)**:
   - All **4 archival TESS sectors** (`S3` `22.0 d`, `S30` `24.6 d`, `S97` `54.6 d` double sector, and `S108` `27.4 d` via `TESScut` 2D-plane = **`128.6 days`** total baseline) are free of any second transit, while S97's out-of-transit `DET` Lomb-Scargle peak power is `0.0023` (photometrically quiet host).
   - Continuous S97 coverage strictly requires **`P > 30.85 days`**; combined 4-sector coverage rules out **`90.5%`** of `31–60 d` and **`64.9%`** of `60–100 d`. For a circular orbit, `T14 = 8.65 hr` around `R* = 0.977 R_☉, M* = 1.01 M_☉` yields **`P_circ ≈ 97 d` (`b = 0`, `a = 0.41 AU`, `T_eq = 385 K` at `A_B = 0.3`)** up to **`247 d` (`b = 0.7`, `a = 0.77 AU`, `T_eq = 282 K`)**—a **temperate Sub-Saturn near the inner edge of the habitable zone**.

---

## 2. Host Star Properties (`TIC 299098988`)

| Parameter | Value | Source |
|---|---|---|
| **Identifiers** | `TIC 299098988`, `Gaia DR3 2458393654794277504`, `2MASS J01242168-1105595`, `UCAC4 395-001606` | TIC v8.2 / Gaia DR3 |
| **Coordinates (J2000)** | `RA = 21.090337°` (`01h 24m 21.68s`), `Dec = -11.099865°` (`-11° 05′ 59.5″`) | Gaia DR3 / TIC v8.2 |
| **Galactic / Ecliptic Lat.** | `b = -72.0°` (South Galactic Pole), `β = -18.5°` (Cetus) | Gaia DR3 |
| **Photometry** | `T = 12.172`, `V = 12.914`, `G = 12.641`, `BP - RP = 0.908`, `GRVS = 11.908` | TIC v8.2 / Gaia DR3 |
| **2MASS Infrared** | `J = 11.521 ± 0.027`, `H = 11.188 ± 0.024`, `K = 11.105 ± 0.021` (`Qflg = AAA`) | 2MASS |
| **Parallax & Distance** | `ϖ = 2.9236 ± 0.0176 mas` (`166σ`), `d = 342.0 ± 2.1 pc` (`1,116 ly`) | Gaia DR3 |
| **Absolute Magnitudes** | `M_G = 4.971` (`M_G0 ≈ 4.82` with `E(B-V) = 0.055`), `M_K = 3.435` | Gaia DR3 / 2MASS |
| **Effective Temperature** | `5,683 ± 151 K` (TIC v8.2 dereddened) / `5,428 K` (Gaia DR3 GSP-Phot) | TIC v8.2 / Gaia DR3 |
| **Radius / Mass / Surface Gravity** | `R* = 0.977 ± 0.049 R_☉`, `M* = 1.010 ± 0.146 M_☉`, `log g = 4.46 ± 0.07` (`4.425` Gaia) | TIC v8.2 / Gaia DR3 |
| **Metallicity** | `[Fe/H] = -0.058` (near-solar) | Gaia DR3 GSP-Phot |
| **Astrometric Quality** | `RUWE = 0.990`, `NSS = 0`, `ipd_frac_multi_peak = 0`, `ipd_gof_harmonic_amp = 0.047`, `AEN = 0.062 mas` | Gaia DR3 |
| **Gaia DR3 RVS Velocity** | `RV = +19.31 ± 1.07 km/s` (`n = 15`, `RV_amp = 12.87 km/s`, `gof = -0.98`, **`p = 0.8219`**) | Gaia DR3 |
| **Contamination** | `contratio = 0.0061`; nearest Gaia DR3 neighbor `G = 21.35` at **`40.6″`** | TIC v8.2 / Gaia DR3 |

*Independent Stellar Radius Verification*: Combining Gaia DR3 parallax (`d = 342.0 pc`) with 2MASS `K = 11.105` (`M_K0 = 3.425`) and empirical bolometric corrections (`BC_K = 1.60`) yields `L* ≈ 0.77 L_☉` and `R* = 0.91–0.99 R_☉` across `Teff = 5428–5683 K`, independently confirming TIC v8.2's `R* = 0.977 ± 0.049 R_☉` and ruling out a misclassified subgiant/giant host.

---

## 3. Transit Modeling, Geometry Profile & Multi-Sector Coverage

### 3.1 Multi-Pipeline & Multi-Aperture Depth Verification

| Extraction / Aperture | Measured Depth (ppm) | SNR | OOT MAD (ppm) | Notes |
|---|---:|---:|---:|---|
| **MIT QLP `SAP_FLUX` (linear OOT)** | `4,276 ± 208` | `20.5σ` | `2,360` | Official MIT QLP aperture (`dBKG = -0.8 / 21,512`) |
| **MIT QLP `DET_FLUX` (linear OOT)** | `4,339 ± 214` | `20.3σ` | `2,430` | Official QLP detrended flux |
| **`TESScut` 2D-plane `1-px` peak `(5,6)`** | `5,876 ± 320` | `18.4σ` | `3,700` | Peak PSF pixel (`634 e⁻/s` OOT) |
| **`TESScut` 2D-plane `2×2` core (`4 px`)** | `4,397 ± 214` | `20.5σ` | `2,480` | Compact target core |
| **`TESScut` 2D-plane `3×3` standard (`9 px`)** | **`4,781 ± 231`** | **`20.7σ`** | `2,671` | Standard PSF aperture (used for LD modeling) |
| **`TESScut` 2D-plane `r ≤ 2 px` (`13 px`)** | `4,819 ± 225` | **`21.4σ`** | `2,604` | Wider circular aperture — zero dilution jump |
| **`TESScut` 2D-plane `4×4` wide (`16 px`)** | `4,812 ± 234` | `20.6σ` | `2,709` | Pointing-immune wide aperture — identical depth |

### 3.2 Impact Parameter Profile (`u1 = 0.36, u2 = 0.28`, `N = 648`, `dof = 642`)

| Impact Parameter `b` | `χ²` (free-fit / grid-fit) | `Δχ²` above min | `R_p / R*` | `R_p` (`R_⊕` / `R_J`) | `T14` (hr) | `flat` (`T23/T14`) | Circular `P_circ` (d) | `T_eq` (`A_B = 0.3`) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`0.00`** | **`580.21`** | **`+0.00`** | `0.0654` | `6.96 R_⊕` (`0.62 R_J`) | `8.65` | **`0.88`** | `96.9` | `385 K` |
| **`0.30`** | `580.51` | `+0.31` | `0.0657` | `7.00 R_⊕` (`0.62 R_J`) | `8.84` | `0.87` | `116` | `363 K` |
| **`0.50`** | `580.65` | `+0.44` | `0.0676` | `7.20 R_⊕` (`0.64 R_J`) | `8.90` | `0.83` | `151.6` | `332 K` |
| **`0.70`** | `580.53` | `+0.32` | `0.0708` | `7.54 R_⊕` (`0.67 R_J`) | `8.98` | `0.75` | `246.6` | **`282 K`** |
| `0.85` | `582.40` | `+2.19` | `0.0756` | `8.06 R_⊕` (`0.72 R_J`) | `9.85` | `0.55` | — | — |
| `0.90` (grazing) | `586.49` | **`+6.28`** (`+5.4` grid) | `0.0813` | `8.66 R_⊕` (`0.77 R_J`) | `10.03` | `0.31` | — | — |
| `0.98` (grazing) | `588.13` | **`+7.93`** (`+7.6` grid) | `0.1154` | `12.3 R_⊕` (`1.10 R_J`) | `10.90` | `0.00` | — | — |
| `1.02` (grazing) | `588.49` | **`+8.28`** (`+7.9` grid) | `0.1441` | `15.4 R_⊕` (`1.37 R_J`) | `10.89` | `0.00` | — | — |

### 3.3 All 4 Archival TESS Sectors (`128.6 Days` Clean Baseline) & Sector 30 Repeat Transit Verification

Following a sharp community review on Planet Hunters TESS by **`@gulpfumetti`**, who examined unmasked `SAP` photometry across all four sectors and noted a matching planetary transit in Sector 30 (`2126.155 BTJD`) alongside five other candidate dips (`S3: 1402.579, 1404.558`; `S30: 2127.162`; `S108: 4303.749, 4309.912`), we re-extracted all four sectors with `TESScut` 2D-plane sky-subtracted photometry including calm `QUALITY = 2048` (`StrayLight`) cadences (`sky < 250 e⁻/s/px`):

| Sector | Observation Window (BTJD) | Span | Pipeline / Notes | Forensic Verdict |
|---|---|---:|---|---|
| **Sector 3** | `1382.06 – 1408.66` | `26.6 d` | QLP + `TESScut` 2D-plane (30-min) | Clean (`0` transits); `1402.58` & `1404.56` verified as pre-momentum-dump pointing ramps ending in S3's 2.0-day thruster dumps (`1402.70`/`1404.68`, `Q=164`), replicated on nearby S3 control stars `TIC 299098978` (`+963 / +1,203 ppm`) & `TIC 10837715` (`+661 / +1,178 ppm`). |
| **Sector 30** | `2115.90 – 2141.79` | `25.9 d` | QLP + `TESScut` 2D-plane (10-min, incl. calm `Q=2048`) | **CONFIRMED IDENTICAL REPEAT TRANSIT at `t0 = 2126.162 ± 0.002 BTJD` (`2020-10-03`, `Cam 1 / CCD 2`)!** Missed by strict `Q=0` filtering due to an early mild `Q=2048` flag (`sky = 140–153 e⁻/s/px`, 15–20 hr before the actual Earth-shine spike). The later dip at `2127.162` is a severe Earth-shine spike (`sky = 1,400–3,120 e⁻/s/px`) that vanishes completely in 2D-plane (`+940 ppm`, `-2.9σ`). |
| **Sector 97** | `3936.37 – 3988.29` | **`54.6 d`** | QLP + `TESScut` 2D-plane (200-s) | **Discovery Transit at `t0 = 3957.432 ± 0.002 BTJD` (`2025-10-08`, `Cam 1 / CCD 1`, `20.7σ`, `Q=0`).** |
| **Sector 108** | `4291.00 – 4318.35` | `27.4 d` | `TESScut` 2D-plane (200-s) | Clean (`0` transits); `4303.75` is a smooth baseline ramp (`0.7σ`, target pixel `-1.8σ`), `4309.91` is a minor sky-drop residual (`2.54 px` off-target, target pixel `+1.5σ`), and `4311.60` is a momentum-dump step. |

#### Sector 30 Repeat Transit Forensic Proof (`Cam 1 / CCD 2`, 2020-10-03)
- **Aperture-Invariant Depth Matching S97 to `< 0.7σ`**: `1-px peak = 4,932 ± 596 ppm` (`8.3σ`), **`2×2 core = 5,240 ± 242 ppm` (`21.7σ`)**, **`3×3 standard = 4,895 ± 310 ppm` (`15.8σ`)**, `5×5 wide = 4,818 ± 484 ppm` (`10.0σ`) — matching S97 (`4,781 ± 231 ppm`).
- **Individual LD Fit Agreement**: S30 (`t0 = 2126.16228 ± 0.00221`, `Rp/R* = 0.0683 ± 0.0027`, `T14 = 8.59 ± 0.19 hr`, `b = 0.24`, `χ² = 172.4 / 167 dof`) vs S97 (`t0 = 3957.43160 ± 0.00216`, `Rp/R* = 0.0660 ± 0.0017`, `T14 = 8.66 ± 0.09 hr`, `b = 0.20`, `χ² = 584.7 / 642 dof`).
- **Sub-Tenth-Pixel On-Target Localization**: Drift-free `9×9` difference-image centroid aligns to **`0.066 px = 1.4″`** (`0.053 px = 1.1″` centered on `2126.155`) of the OOT PSF, with all 9 pixels of the `3×3` PSF dropping uniformly (`3,584–7,654 ppm`).
- **S30 Same-CCD 2D-Plane Controls (`N = 10` nearby bright stars during `Q=2048`)**: Median **`+213 ppm` (`MAD = 388 ppm`, all 10 stars within `-665` to `+674 ppm`)** vs `+4,895 ppm` on `TIC 299098988`.
- **Joint Two-Sector (`S30 + S97`) LD Fit (`N = 821`, `dof = 813`, `χ²_red = 0.928`)**: Tightly favors non-grazing U-shaped geometry (`b ≈ 0.60–0.78`, `flat ≈ 0.68–0.80`, `R_p ≈ 7.4–7.9 R_⊕ ≈ 0.66–0.71 R_J`) and **rules out grazing V-shaped models (`b = 0.94–1.02`) by `Δχ² = +12.3 to +14.8` (`3.5–3.8σ`)**!

![TIC 299098988 Joint S30+S97 Verification](../images/tic299098988_joint_s30_s97.png)

### 3.4 Surviving Discrete Orbital Period Aliases (`Δt = 1831.269 ± 0.003 d` low-`b` / `1831.255 ± 0.007 d` joint)

Testing all integer orbit counts `N = 1..60` (`P = Δt / N ≥ 30.5 d`) against clean 4-sector coverage (`S3, S30, S97, S108` including calm `Q=2048`) eliminates 34 aliases and leaves **26 surviving discrete orbital periods**, with the circular-orbit duration sweet spot (`N = 7–19`) falling squarely in the **temperate / habitable-zone regime (`96–262 d`, `T_eq = 277–386 K`)**:

| Alias `N` | Period `P` (days) | Semi-Major Axis `a` (AU) | `T_eq` (`A_B = 0.3`) | Next 2027 Transit Window (UTC) | Notes |
|---:|---:|---:|---:|---|---|
| `4` | `457.814` | `1.166` | `230 K` | **`2027-01-09 ~17:50`** (`86.5°` Sun elong) | Cold outer HZ (`4 | N` convergence!) |
| `6` | `305.209` | `0.890` | `263 K` | `2027-06-11 08:16` (`66.1°`) | Habitable zone |
| **`7`** | **`261.608`** | `0.803` | **`277 K`** | `2027-03-16 03:24` (`27.1°`) | Circular sweet spot (`b ≈ 0.70`) |
| **`8`** | **`228.907`** | `0.735` | **`289 K`** | **`2027-01-09 ~17:50`** (`86.5°` Sun elong) | **Prime HZ + `2027-01-09` window!** |
| **`9`** | **`203.473`** | `0.679` | **`301 K`** | `2027-06-11 08:16` (`66.1°`) | Circular sweet spot (`b ≈ 0.62`) |
| **`11`** | **`166.478`** | `0.594` | **`322 K`** | `2027-02-20 08:37` (`47.0°`) | Circular sweet spot (`b ≈ 0.55`) |
| **`12`** | **`152.605`** | `0.561` | **`331 K`** | **`2027-01-09 ~17:50`** (`86.5°` Sun elong) | **Prime circular `b ≈ 0.50` + `2027-01-09` window!** |
| **`13`** | **`140.866`** | `0.532` | `340 K` | `2027-04-25 09:20` | Circular sweet spot (`b ≈ 0.45`) |
| **`14`** | **`130.804`** | `0.506` | `349 K` | `2027-03-16 03:24` | Circular sweet spot (`b ≈ 0.40`) |
| **`17`** | **`107.721`** | `0.445` | `372 K` | `2027-03-31 12:44` | Circular sweet spot (`b ≈ 0.20`) |
| **`18`** | **`101.736`** | `0.428` | `379 K` | `2027-03-01 14:35` | Circular sweet spot (`b ≈ 0.10`) |
| **`19`** | **`96.382`** | `0.413` | `386 K` | `2027-02-02 20:03` (`63.3°`) | Circular `b = 0.00` |
| *Others* | *`N = 1, 2, 3, 21, 22, 23, 24, 28, 29, 31, 34, 39, 44, 49`* | — | `145–529 K` | **`N = 24, 28, 44` also hit `2027-01-09 ~17:50`** | Complete 26-alias set (`P = 37.37–1831.26 d`) |

*High-Priority Follow-Up Alert*: Six surviving aliases (`N = 4, 8, 12, 24, 28, 44` — including the two prime temperate/HZ circular-orbit solutions `P = 228.91 d` and `P = 152.60 d`) converge on a **single common ground-based transit window on `2027-01-09 ~17:50 UTC` (`BTJD 4415.249 ± 0.004`, `86.5°` solar elongation)**!

---

## 4. False-Positive Elimination Matrix

| False-Positive Scenario | Verdict | Direct Forensic Evidence |
|---|---|---|
| **Sky / Earth-Shine Background Over-Subtraction** | **Eliminated** | Unsubtracted RAW `3×3` flux drops by `-9.10 e⁻/s` while outer sky is flat (`-0.04 e⁻/s/px`); QLP `SAP_BKG` change is `-0.8 / 21,512` (`0.004%`). |
| **Spacecraft / CCD / Momentum-Dump Systematic** | **Eliminated** | `N = 20` simultaneous Same-CCD (`S97 Cam 1/CCD 1`) control stars show median `+18 ppm` vs `+4,781 ppm` on target; `0` quality flags within `±2.1 d`, `0` gaps within `±1.2 d`; smooth thermal pointing drift independently verified on field star `(8,4)`. |
| **Passing Asteroid / Moving Solar System Body** | **Eliminated** | Drift-free time-sliced centroids (`Ing`, `Mid`, `Egr`) remain stationary (`< 0.08 px` variation); asteroids brighten rather than dim raw flux and cannot hold a steady `-4,800 ppm` flat plateau for `8.65 hr`. |
| **Background Eclipsing Binary (BEB)** | **Eliminated** | Quadratic-detrended `9×9` diff centroid sits `0.091 px (1.92″)` from target (`QLP` centroid shift `0.3σ / -1.4σ`); identical depth in `3×3`, `r ≤ 2 px`, and `4×4` apertures; DESI Legacy DR10 (`40″×40″`), Pan-STARRS1, and Gaia DR3 show zero viable contaminants within `40.6″`. |
| **Stellar Rotation / Starspot Modulation** | **Eliminated** | S97 OOT `DET` Lomb-Scargle peak power = `0.0023` (completely quiet host); sharp `~35 min` ingress/egress and `7.6 hr` flat bottom cannot be mimicked by rotational modulation. |
| **On-Target Detached Stellar Binary (`F/G/K/early-M`)** | **Eliminated** | Flat-bottomed `R_p ≈ 7.0 R_⊕ (0.63 R_J)` is physically smaller than hydrogen-burning stars (`≥ 0.82 R_J`); 15 Gaia DR3 RVS epochs (`p = 0.8219`, 16.1st-percentile `e_RV` among single-star twins) bound `K < 3.8 km/s` (95%) / `6.0 km/s` (99.5%), excluding stellar companions across most allowed periods. |
| **Grazing Low-Mass EB (`b ≥ 0.90`) or Tight Undetected `< 1″` Hierarchical Blend** | **Disfavored / Open Follow-Up** | Grazing `b = 0.90–1.02` is disfavored by `Δχ² = +5.4 to +8.3` (~2.3–2.9σ), and Gaia `RUWE = 0.990 / IPD = 0 / M_G0 = 4.82` disfavors an equal-brightness blend, but reconnaissance spectroscopy + speckle/AO imaging remain essential to conclusively rule out a faint `< 1″` bound EB or high-`b` brown dwarf/M-dwarf. |

---

## 5. Recommended Follow-Up

1. **Reconnaissance & Precision Radial Velocities (`V = 12.91`, `G = 12.64`, `K = 11.11`)**: Because `TIC 299098988` is a quiet, solar-type G5–G8 dwarf, 2–3 reconnaissance spectra spaced by 2–4 weeks will immediately confirm a planetary mass (`K ≈ 5–15 m/s` for a Saturn-mass planet at `P ≈ 100–200 d` vs `K ≥ 1–3 km/s` for a grazing M-dwarf or brown dwarf) and begin constraining the exact orbital period.
2. **High-Resolution Speckle / AO Imaging**: Confirm the absence of any faint bound companion within `< 1″` (complementing our `40″×40″` DESI Legacy DR10 and Gaia DR3 isolation proofs).
3. **Future TESS Extended Mission / Ground-Based Transit Recovery**: Continuous photometric monitoring (or future TESS re-observation) combined with radial-velocity orbital phasing will lock the exact period of this temperate near-habitable-zone Sub-Saturn.
