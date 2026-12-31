# TIC 234510711 — Unreported 5-Sector Flat-Bottomed Warm Jupiter Candidate with −9.14 hr TTV Signal

**Discovery Date:** 2026-12-31  
**Pipeline Batch:** `hunt_s0103_qlp_s103_cam4_midfgk` (Batch #57, Sector 103 Camera 4, 200-s MIT QLP FFI)  
**Primary Aliases:** `TIC 234510711` | `Gaia DR3 4902633807503433472` | `2MASS 00523127-6115043` | `ALLWISE J005231.29-611504.3` | `UCAC4 144-000819` | `APASS 29739881`  
**Coordinates (J2000):** $\alpha = 00^{\text{h}}52^{\text{m}}31.30^{\text{s}}$ ($13.13043^\circ$), $\delta = -61^\circ15'04.2''$ ($-61.25118^\circ$)  
**Disposition:** **Unreported 5-Sector Flat-Bottomed Warm Jupiter Candidate (`R_p = 0.96–1.00 R_J`, `P ≈ 28.818 d`) with a Massive `−9.14 hr` (`−108.8σ`) Dynamical TTV Signal** — Published on **[Planet Hunters TESS `Planets!`](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4216564)** (`2026-12-31 13:08 UTC`), Ready for CTOI Review, Ground-Based Photometric TTV Monitoring, and Radial-Velocity Follow-Up

![TIC 234510711 Six-Panel Discovery Proof](../images/tic234510711_discovery_proof.png)

---

## 1. Executive Summary

We report the discovery of an unreported, flat-bottomed, Jupiter-sized Warm Giant exoplanet candidate transiting the isolated F8V/F9V star **`TIC 234510711`** ($T = 12.522$, $G = 12.873$, $d = 602.9 \pm 4.7\text{ pc}$, $R_* = 1.216\,R_\odot$, $M_* = 1.117\,M_\odot$, `RUWE = 1.008`, `NSS = 0`).

Initially flagged in **TESS Sector 103 (May 2026)** during our virgin MIT QLP FFI survey, a targeted full-archive `TESScut` + QLP inspection across all **10 on-silicon TESS sectors (`S1, S2, S28, S29, S68, S69, S95, S96, S103, S104`; off-silicon in `S105`)** recovered **five independent, identical `4.1-hour`, flat-bottomed transits spanning six years (`2020–2026`)**:
- **Why it escaped prior discovery for 8 years:** Its orbital period (**$P \approx 28.818\text{ d}$**) lies in near-2:1 resonance with TESS's ~13.7–14.4-day spacecraft orbit, placing earlier predicted transits squarely inside physical downlink gaps in **Sectors 1, 2, 28, 68, and 104**, while the two earlier detections (**Sector 29** `2020-08-26` and **Sector 69** `2023-09-04`) were masked by standard QLP quality bitmasks (`Q = 4096` in S29; `Q = 128` in S69).
- **Flat-bottomed planetary geometry (`6.8–7.1σ` non-grazing proof):** A 5-sector TTV-aligned smooth 32-point Gauss-Legendre quadratic limb-darkened joint fit (`N = 2,065`, $\chi^2_{\text{red}} = 0.985$ in `3×3` 2D-plane / `1.060` in `2×2` optimal) yields **$R_p = 10.76\text{–}11.21\,R_\oplus$ ($0.960\text{–}1.000\,R_J \pm 0.05\,R_J$)**, **$T_{14} = 4.04\text{–}4.10\text{ hr}$**, **$b = 0.00$** ($b \le 0.70$ at $2\sigma$, $b \ge 0.85$ rejected at $4.4\sigma$), and **flat-bottom ratio `flat = 0.844–0.850`**, rejecting grazing V-shaped models ($b = 0.95\text{–}1.02$) by **$\Delta\chi^2 = +44.2\text{ to }+51.1$ ($6.6\text{–}7.1\sigma$)**.
- **Massive Non-Linear Transit Timing Variation (`−9.14 hr`, `−108.8σ`!) & Orbital Eccentricity:** While `S29`, `S95`, `S96`, and `S103` align linearly at **$P = 28.81841\text{ d}$** ($\chi^2 = 1.8 / 2\text{ dof}$), the **Sector 69** (`E = −25`, `2023-09-04`) transit arrives **$−9.14 \pm 0.08\text{ hours}$ ($−0.381\text{ d}$, $−108.8\sigma$)** early—verified on-target (`off = 0.094 px = 1.97″`, `16.1σ` `2×2`, `16.0σ` QLP `SAP`, `N = 10` Same-CCD controls median `−36 ppm`), while the nominal linear time in S69 (`3183.46 BTJD`) is completely flat (`+139 ppm`) and `S68` (`E = −26`) consequently shifted `~8 hr` prior to sector start. A 9-hour timing shift over 2–3 yr cannot be caused by light-travel-time effects (which would require $>65\text{ AU}$ / $>400\text{ yr}$), pointing instead to **strong dynamical gravitational perturbation** (e.g., a resonant or eccentric planetary/substellar perturber, analogous to `TOI-216` or `TOI-4504`). Independently, the short duration ($4.08\text{ hr}$ vs circular $T_{14,\text{circ}}(b=0) = 7.04\text{ hr}$) combined with $b < 0.70$ requires **moderate orbital eccentricity ($e \gtrsim 0.35\text{–}0.50$, transiting near periastron)**.

---

## 2. Zero-Miss Worldwide Novelty Verification (2026-12-31)

| Database / Archive | Query Scope | Result |
|---|---|---|
| **NASA Exoplanet Archive (`pscomppars`, `toi`)** | `tic_id = 'TIC 234510711'`, `tid = 234510711` | **0** |
| **ExoFOP-TESS (Live JSON + HTML `edit_obsnotes.php`)** | `id = 234510711` (TOIs, CTOIs, ObsNotes, TS, Spec, Imaging) | **0 / 0 / 0 / 0 / 0** |
| **Planet Hunters TESS Talk API (`project-7929`)** | `234510711`, `TIC 234510711`, `4902633807503433472` | **0** |
| **ExoMAST (`identifiers`, `tces`)** | `TIC 234510711` (FFI-only across all 10 on-silicon sectors) | **0** |
| **ESA Gaia DR3 Variability & Binaries** | `vari_summary`, `vari_eclipsing_binary`, `vari_classifier_result`, `nss_two_body_orbit` | **0 / 0 / 0 / 0** |
| **Prša et al. (2022) TESS-EB & Local Catalogs** | `234510711` | **0** |
| **Literature & Web Indices** | `TIC 234510711`, `Gaia DR3 4902633807503433472`, `2MASS 00523127-6115043`, `ALLWISE J005231.29-611504.3`, `UCAC4 144-000819`, `APASS 29739881`, `zenodo.org`, `github.com`, `arxiv.org`, `aavso.org`, `skydex.org`, `eso.org` | **0** |

---

## 3. Host Star Characterization & Gaia DR3 Single-Star Proof

| Parameter | Value | Source |
|---|---|---|
| **TESS Magnitude ($T$)** | $12.5215$ | TIC v8.2 |
| **Gaia Magnitudes ($G / B_P / R_P$)** | $12.8729 / 13.1366 / 12.4550$ ($B_P - R_P = 0.6816$) | Gaia DR3 |
| **2MASS Magnitudes ($J / H / K_s$)** | $12.009 / 11.752 / 11.708$ | TIC v8.2 / 2MASS |
| **Parallax ($\pi$) & Distance ($d$)** | $1.6586 \pm 0.0130\text{ mas}$ ($d = 602.9 \pm 4.7\text{ pc}$) | Gaia DR3 |
| **Effective Temperature ($T_{\text{eff}}$)** | $6103\text{ K}$ (GSP-Phot) / $6112\text{ K}$ (TIC) | Gaia DR3 / TIC v8.2 |
| **Surface Gravity ($\log g$) & Metallicity** | $\log g = 4.257$, $[\text{Fe/H}] = -0.27$, $A_G = 0.0023$ | Gaia DR3 GSP-Phot |
| **Stellar Radius ($R_*$)** | **$1.216\,R_\odot$** (FLAME) / $1.206\,R_\odot$ (GSP-Phot) / $1.237\,R_\odot$ (TIC) / $1.165\,R_\odot$ (indep. 2MASS $K_s$) / $1.241\,R_\odot$ (indep. Gaia $G$) — **all 5 agree within 3%!** | Multi-source cross-check |
| **Stellar Mass ($M_*$) & Age** | $1.117\,M_\odot$ (FLAME; TIC $1.15\,M_\odot$), Age $= 3.86\text{ Gyr}$ | Gaia DR3 FLAME |
| **Astrometric Quality** | `RUWE = 1.008`, `NSS = 0`, `IPD = 2`, `AEN = 0.086 mas` (**52.3rd percentile** of 300 matched single-star twins, median `0.085 mas`) | Gaia DR3 |
| **Optical Isolation** | **0 Gaia DR3 stars within `47.62″`** (`contratio = 0.0101`; nearest star `G = 15.15` at `47.62″`); visually verified on `40″×40″` DESI Legacy DR10 deep color cutout | Gaia DR3 + DESI DR10 |
| **Gaia DR3 Radial Velocity (`N = 20`)** | $\text{RV} = +15.45 \pm 1.74\text{ km/s}$ (**19.0th percentile** among 300 matched single-star twins, median `1.989 km/s`) → Monte Carlo bounds $M_c < 0.11\,M_\odot$ ($\sim 94\%$), $< 0.18\,M_\odot$ ($\sim 3\sigma$, $p = 0.0036$), $< 0.22\,M_\odot$ ($p = 0.0007$) | Gaia DR3 RVS + 300-twin MC |

---

## 4. All-Sector Transit & Gap Inventory (10 On-Silicon Sectors, 2018–2026)

| Sector (Cam/CCD) | Epoch $E$ | Date (UTC) | Observed / Predicted Midpoint (BTJD) | $T_{14}$ (hr) | `TESScut` `3×3` / `2×2` Depth & SNR | Official QLP `SAP` / `DET` | Centroid `off_OOT` & `RAW3 vs 9·dsky` | Same-CCD `N = 10` Controls Median | Status / Note |
|---|---:|---|---|---:|---|---|---|---|---|
| **S001** | `−89` | 2018-08-08 | `~1339.22` (pred) | — | — | — | — | — | **Downlink gap** (`1338.43–1339.78`) |
| **S002** | `−88` | 2018-09-06 | `~1368.04` (pred) | — | — | — | — | — | **Downlink gap** (`1367.04–1368.68`) |
| **S028** | `−64` | 2020-07-28 | `~2059.55` (pred) | — | — | — | — | — | **Before sector start** (`2061.92`) |
| **S029** (`3/2`) | **`−63`** | **2020-08-26** | **`2088.36438 ± 0.00250`** | `4.59` | `11,179` (`13.7σ`) / `7,604 ppm` (`11.1σ`) | `+7,620` / `+4,620 ppm` (`Q=4096`) | Peak px `(5,4)` exact; `−7.66` vs `+1.07` | `+1,715 ppm` (start settle) | **CONFIRMED TRANSIT #1 (`600s`, `Q=0` in TESScut)** |
| **S068** | `−26` | 2023-08-06 | `~3154.27` (TTV-shifted) | — | `0` dips in calm S68 | — | — | — | **Before sector start** (`3154.61`, shifted `~8 hr` early by TTV!) |
| **S069** (`3/2`) | **`−25`** | **2023-09-04** | **`3183.08316 ± 0.00350`** | `4.08` | `7,762` (`13.4σ`) / `7,632 ppm` (`16.1σ`) | `+6,923 ± 432` (`16.0σ`) / `+6,847 ppm` | `0.094 px (1.97″)`; `−9.40` vs `−0.64` | **`−36 ppm`** | **CONFIRMED TRANSIT #2 (`Q=128`, `−9.14 hr` TTV!)** |
| **S095** (`3/1`) | **`0`** | **2025-08-16** | **`3903.92741 ± 0.00300`** | `4.13` | `8,315` (`16.7σ`) / `7,714 ppm` (`16.8σ`) | `+6,676 ± 337` (`19.8σ`) / `+4,784 ppm` | `0.069 px (1.44″)`; `−8.30` vs `+0.36` | **`−73 ppm`** | **CONFIRMED TRANSIT #3 (`200s`)** |
| **S096** (`3/2`) | **`+1`** | **2025-09-14** | **`3932.74141 ± 0.00250`** | `4.09` | `8,280` (`15.4σ`) / `8,116 ppm` (`14.8σ`) | `+5,891 ± 360` (`16.4σ`) / `+5,840 ppm` | `0.171 px (3.59″)`; `−11.80` vs `−0.56` | **`+492 ppm`** | **CONFIRMED TRANSIT #4 (`200s`)** |
| **S103** (`4/2`) | **`+9`** | **2026-05-02** | **`4163.28607 ± 0.00600`** | `4.08` | `6,338` (`12.8σ`) / `6,101 ppm` (`14.4σ`) | `+5,551 ± 376` (`14.8σ`) / `+3,569 ppm` | `0.092 px (1.92″)`; `−7.65` vs `−1.03` | **`+126 ppm`** | **CONFIRMED TRANSIT #5 (`200s`, Discovery Sector!)** |
| **S104** | `+10` | 2026-05-31 | `~4192.10` (pred) | — | — | — | — | — | **Earth-point gap** (`4191.95–4192.47`, `sky = 0`) |
| **S105** | `+11` | 2026-06-29 | `~4220.92` (pred) | — | — | HTTP 404 | — | — | **Off-silicon** (CCD edge gap) |

---

## 5. Joint Transit Model, Grazing Rejection & False-Positive Gauntlet

### 5.1 5-Sector TTV-Aligned Smooth 32-pt Gauss-Legendre Quadratic-LD Fit
Using Claret (2017) TESS limb-darkening coefficients for $T_{\text{eff}} = 6100\text{ K}, \log g = 4.26, [\text{Fe/H}] = -0.27$ ($u_1 = 0.28, u_2 = 0.30$) across `N = 2,065` cadences:
- **`3×3` 2D-plane sky-subtracted (`χ² = 2030.1 / 2061 dof`, `χ²_red = 0.985`)**:
  - Best fit: **$b = 0.00$**, **$T_{14} = 4.10\text{ hr}$**, **$R_p / R_* = 0.0845$** → **$R_p = 11.21 \pm 0.56\,R_\oplus$ ($1.000 \pm 0.050\,R_J$)**, **`flat = 0.844`**.
  - Grazing rejection profile: $b = 0.40$ ($\Delta\chi^2 = +0.4$), $b = 0.60$ ($+1.6$), $b = 0.70$ ($+3.9$), $b = 0.85$ (**$+20.1$, $4.5\sigma$**), $b = 0.90$ (**$+36.2$, $6.0\sigma$**), $b = 0.95$ (**$+44.2$, $6.6\sigma$**), $b = 0.98$ (**$+46.1$, $6.8\sigma$**), $b = 1.02$ (**$+47.4$, $6.9\sigma$**).
- **`2×2` optimal aperture (`χ² = 2185.1 / 2061 dof`, `χ²_red = 1.060`)**:
  - Best fit: **$b = 0.00$**, **$T_{14} = 4.04\text{ hr}$**, **$R_p / R_* = 0.0811$** → **$R_p = 10.76 \pm 0.54\,R_\oplus$ ($0.960 \pm 0.048\,R_J$)**, **`flat = 0.850`**.
  - Grazing rejection: $b = 0.85$ (**$+18.9$, $4.3\sigma$**), $b = 0.95$ (**$+47.4$, $6.9\sigma$**), $b = 0.98$ (**$+49.7$, $7.0\sigma$**), $b = 1.02$ (**$+51.1$, $7.1\sigma$**).

### 5.2 Secondary Eclipse, Ellipsoidal Modulation & Background EB Elimination
- **Circular Phase-0.5 Secondary Null:** Stacked across 5 covered epochs (`S29, S68, S69, S95, S96`) in local-detrended `SAP_FLUX` gives **`+2 ± 167 ppm` (`+0.01σ`)** (10-sector `DET_FLUX` gives `+58 ± 170 ppm`, `+0.34σ`), rejecting a half-period ($P/2 = 14.41\text{ d}$) twin EB at `$>35\sigma$`.
- **All-Phase Eccentric Secondary Scan ($\phi \in [0.03, 0.97]$):** Scanning all 941 phase bins across 10 sectors (`N = 62,712`, median $1\sigma = 142\text{ ppm}$, $3\sigma \approx 427\text{ ppm}$) reveals **no coherent multi-sector eccentric secondary eclipse** at any phase (the single highest `DET` bin at $\phi = 0.792$ is driven solely by a sector-end ramp in S69 at `3206.29 BTJD`, with all other 9 sectors showing no matching eclipse).
- **10-Sector Out-of-Transit Ellipsoidal Tide (`N = 61,006` `DET_FLUX`):** $A_{\text{ell}} = +6.1 \pm 16.7\text{ ppm}$ (**`+0.36σ`** — zero tidal distortion).
- **Pixel-Level Centroids, Aperture Stability & Optical Isolation:** All four 200-s transits lock within **`0.069–0.171 px` (`1.44″–3.59″`)** of the OOT PSF across three different TESS CCDs (`Cam 3/CCD 1`, `Cam 3/CCD 2`, `Cam 4/CCD 2`) with flat `3×3 / 5×5 / 7×7` aperture profiles (`6,687 / 6,749 / 6,333 ppm` in S103; `7,810 / 8,193 / 7,323 ppm` in S69), passing zero-sky-subtraction `RAW3` checks on every single transit, and DESI Legacy DR10 + Gaia DR3 confirm zero neighbor stars within `47.6″`.

---

## 6. Ephemeris, TTV Discussion & 2027 Follow-Up Windows

- **Reference Linear Ephemeris (`S29, S95, S96, S103`; $\chi^2 = 1.8 / 2\text{ dof}$):**
  $$P_{\text{lin}} = 28.81841 \pm 0.00005\text{ d}, \qquad T_0(E = 0) = 3903.9243 \pm 0.0018\text{ BTJD}$$
- **All-5 Linear Fit:** $\chi^2_{\text{lin}} = 10,033.2 / 3\text{ dof}$ due to **Sector 69 (`E = −25`) arriving `−9.14 ± 0.08 hr` early** (`O − C = −0.381 d`, `−108.8σ`), with `S069` passing every independent validation test (`N = 10` Same-CCD controls `−36 ppm`, `off = 0.094 px`, `16.1σ` `2×2`, `16.0σ` QLP `SAP`, zero pointing shift `dx = −0.016` vs calm `−0.018 px`).
- **Physical Interpretation & Honest Caveats:** While `Gaia DR3` RVS (`N = 20`, `19th` percentile) rules out companions $> 0.18\,M_\odot$ at $\sim 3\sigma$, a late-M dwarf ($0.08\text{–}0.15\,M_\odot$) in a dynamically perturbed hierarchical triple or a brown dwarf cannot yet be fully excluded without precision radial velocities. Conversely, the combination of a $1.0\,R_J$ flat-bottomed transit, moderate eccentricity ($e \gtrsim 0.35\text{–}0.50$), and multi-hour TTVs makes `TIC 234510711` a high-priority target for **southern-hemisphere RV spectroscopy (FEROS / HARPS / Minerva-Australis)** and **wide-window photometric TTV tracking (LCOGT / Brierfield / PEST)**!

### Prime 2027 Southern-Hemisphere Transit Windows *(Note: allow ±10 hr for TTVs!)*

| Epoch $E$ | Nominal Midpoint (BTJD) | Nominal Midpoint (UTC) | Solar Elongation | Notes |
|---:|---:|---|---:|---|
| `+18` | `4422.6557` | `2027-01-17 03:43 UTC` | `64.5°` | Early southern evening window |
| `+23` | `4566.7478` | `2027-06-10 05:55 UTC` | `98.8°` | Prime season opens |
| `+24` | `4595.5662` | `2027-07-09 01:34 UTC` | `111.7°` | Prime Chile / South Africa / Australia |
| `+25` | `4624.3846` | `2027-08-06 21:12 UTC` | `120.2°` | Peak southern observability |
| **`+26`** | **`4653.2030`** | **`2027-09-04 16:51 UTC`** | **`121.5°`** | **Opposition peak (circumpolar at $\delta = -61.3^\circ$!)** |
| `+27` | `4682.0214` | `2027-10-03 12:29 UTC` | `114.8°` | Prime Australia / Chile |
| `+28` | `4710.8398` | `2027-11-01 08:08 UTC` | `102.3°` | Prime southern window |
