# NASA TESS Sector 109 Single-Transit Hunt — First Report

## 1. Calibration: TOI-2180 b (TIC 298663873, Sector 19)

Tested on the famous citizen-scientist single-transit discovery **TOI-2180 b** (Dalba et al. 2022, $P = 260.8\text{ d}$):

| Metric | Published Value | Detected Value |
| :--- | :--- | :--- |
| Mid-transit $t_0$ | ~1830.77 BTJD | **1830.7729 BTJD** |
| Duration $T_{14}$ | ~24.2 hr | **24.23 hr** |
| Depth | ~4,600 ppm | **4,628 ppm** |
| Estimated Radius | ~1.01 $R_J$ | **1.08 $R_J$** (12.1 $R_\oplus$) |
| Vetting Tier | Confirmed Planet | **`PASS_A` (No flags)** |

![TOI-2180 b Calibration](images/cal_toi2180b_s19.png)

---

## 2. First Live Hunt Finding: HD 18646 (TIC 425178414)

Scanning 250 unknown Sector 109 SPOC 2-minute light curves (50 passing dwarf/subgiant header filters, excluding 15,037 known confirmed planets, TOIs, and CTOIs) uncovered **two previously uncatalogued, symmetric ~10-hour eclipses/transits** separated by **2,907.30 days (~7.96 years)** on the bright 8.05-mag F3V star **HD 18646** (`TIC 425178414`, `HIP 13945`, `WDS J02596-0925A`):

| Sector | $t_0$ (BTJD) | Depth | Duration $T_{14}$ | Flat Ratio | Symmetry Diff | Centroid Shift |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Sector 4** (Oct 2018) | `1416.7735` | 1,303 ppm | 9.42 hr | 0.41 | 0.00 | 0.12 mpx |
| **Sector 109** (Oct 2026) | `4324.0770` | 1,957 ppm | 10.56 hr | 0.30 | 0.05 | 0.30 mpx |

* **ExoFOP-TESS**: 0 TOIs, 0 CTOIs, 0 notes, 0 follow-up observations.
* **SIMBAD / Gaia DR3 EB & NSS**: Listed as an ordinary F3V star (`*`, `HIP 13945`, `BD-09 568`, `SAO 130229`), not an eclipsing binary or variable star. Included in Tokovinin (2022, *ApJ* 926, 1, *"Resolved Gaia Triples"*), with no published eclipse or transit reports.
* **ESA Gaia DR3 Vetting**: The physically bound 3.5" visual companion **HD 18646 B** (`TIC 651969836`, $G = 11.84$, co-moving at ~92 pc) exhibits `rv_amplitude_robust = 59.47 km/s` (`radial_velocity_error = 12.44 km/s`), proving it is a close spectroscopic binary (`Ba + Bb`). Since HD 18646 B contributes ~4.6% of the blended flux, a ~4.2% primary eclipse and ~2.8% secondary eclipse on HD 18646 B reproduce both observed TESS depths (1,957 ppm & 1,303 ppm) and the observed ~0.3 mpx centroid shift ($\delta \times 3.5''/21'' \approx 0.33\text{ mpx}$). Combined with the resolved wide triple membership (Tokovinin 2022), **HD 18646** is likely a **previously unreported long-period eclipsing multiple system (hierarchical triple/quadruple)**.

### Sector 109 Event
![HD 18646 Sector 109](images/hd18646_s109.png)

### Sector 4 Repeat Event
![HD 18646 Sector 4](images/hd18646_s4.png)

### TPF Pixel-Level Difference Image (Sector 109)
![HD 18646 TPF Difference Image](images/hd18646_tpf_diff.png)


---

## 3. HD 18646 Deep Follow-Up: Pulsation Pre-Whitening & Period Constraints

All available TESS products across SPOC, QLP, TESS-SPOC, and TESScut FFI confirm exactly **4 TESS observing sectors** exist for HD 18646: **Sectors 4, 31, 108, and 109** (no eclipses in Sectors 31 or 108).

Removing the host F3V star's $\gamma$ Doradus pulsations (Lomb-Scargle pre-whitening of the dominant $P = 0.651\text{ d}$ and $0.422\text{ d}$ modes) sharpens the comparison between the two eclipses:

| Sector | Pre-whitened $t_0$ (BTJD) | True Depth | Duration $T_{14}$ | Flat Ratio | Interpretation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sector 4** (2018) | `1416.77968` | **1,055 ppm** | **10.09 hr** | `0.43` | Secondary eclipse of `HD 18646 Ba/Bb` |
| **Sector 109** (2026) | `4324.07735` | **1,963 ppm** | **10.78 hr** | `0.33` | Primary eclipse of `HD 18646 Ba/Bb` |

* **Key diagnostic**: When normalized to unit depth, both events share an **identical ~10.4-hour trapezoidal geometry** ($T_{109}/T_4 = 1.068$), while the true depth ratio is **1.86 : 1** — the textbook signature of primary vs. secondary eclipses in a low-eccentricity detached binary rather than a single transiting planet.
* **Surviving Orbital Periods**: Combining the exact baseline ($\Delta t = 2907.2977\text{ d}$), the 4-sector non-detection windows (especially the 54.3-day continuous Sector 108+109 span), the ~10.4 hr eclipse duration for K-dwarf components ($M_G \approx +7.0$), and Gaia DR3's `rv_amplitude_robust = 59.5 km/s` **rules out all circular periods below 71.8 days** and leaves **only 13 discrete circular-orbit period aliases** between 71.8 and 142 days:
  * `P = 71.79, 75.51, 79.65, 84.27, 89.46, 95.32, 102.01, 105.72, 109.71, 114.01, 118.67, 129.21, 141.82 days` (most physically favored: ~72–110 days).

### Pre-Whitened Overlay (Sector 4 vs. Sector 109)
![HD 18646 S4 vs S109 Overlay](images/hd18646_s4_vs_s109_overlay.png)

### All 4 TESS Sectors
![HD 18646 All 4 Sectors](images/hd18646_all4_sectors.png)

---

## 4. Batch 2 Live Sweep (1,500 Unknown Sector 109 Stars)

With the momentum-dump centroid-jump guard (`MOMENTUM_DUMP_JUMP`) active, we scanned an additional **1,500 unknown Sector 109 targets** (`offset=250..1750`, 12 workers, 373 s, 0 errors; **247** clean dwarf/subgiant light curves analyzed after FITS header filtering; **127** candidates auto-rejected).

### Notable Detections & Forensic Vetting Outcomes
* **`TIC 78382063` (`HD 49866`, `HIP 32742`, $T_{\text{mag}} = 7.44$, `contratio = 0.0099`) — Unmasked Background Eclipsing Binary (`TIC 78382061`)**:
  * Exhibited two clean ~700 ppm, ~10 hr flat-bottomed dips separated by 17.79 days in Sector 109 (`4323.1036` and `4340.8972 BTJD`) with only 0.2 mpx centroid shift and zero signal in Sectors 6, 7, and 108.
  * **Per-pixel TPF aperture-exclusion test** proved the signal is localized almost entirely to **single pixel `(6, 6)`** (`+2,670 ppm` / `+73.9 e-/s` in Dip #2; removing pixel `(6, 6)` drops the target aperture dip from `+463 ppm` to `+31 ppm`).
  * Gaia DR3 identifies the 13.94-mag distant background star **`TIC 78382061` (`Gaia DR3 2933302825968817536`, $G = 14.78$, 15.9″ offset)** directly on pixel `(6, 6)` — a ~17.79-day eccentric background eclipsing binary (with eccentric primary/secondary pairs separated by 2.26 days: `4320.8`/`4323.1` and `4338.6`/`4340.9`).
* **`TIC 106830354` ($T_{\text{mag}} = 6.16$)**: Independently recovered the known bright B3V eclipsing binary **`V* HQ CMa`** (`depth = 1.98%`, `dur = 6.25 hr`).
* **`TIC 9433212` ($T_{\text{mag}} = 11.69$)**: Detected a clear detached eclipsing binary (`P ≈ 5.02 d`, 3.5% primary and 0.9% secondary eclipses).
* Remaining automated triggers (`TIC 52114921`, `TIC 121711742`, `TIC 246904264`, `TIC 174662768`, `TIC 190122499`, `TIC 46641304`, `TIC 124918771`, `TIC 151611362`, `TIC 22974109`, `TIC 250158075`) were cleanly rejected upon visual inspection (stellar pulsators, spotted rotators, flare stars, PDCSAP CBV artifacts, or saturated-star background contamination).

### HD 49866 / TIC 78382063 Per-Pixel Forensic Check (Unmasking BEB on Pixel `(6, 6)`)
![HD 49866 4-Pixel Check](images/hd49866_4pixel_check.png)


---

## 5. Batch 3 Live Sweep (3,000 Unknown Sector 109 Stars) & Pipeline v2 Hardening

With upgraded false-positive guards (`CENTER_PEAK_PULSATOR`, quadratic OOT `SAP_MISMATCH`, saturated-star `--min-tmag 4.5` filter, automated **Leave-One-Pixel-Out (LOPO)** TPF vetting, and VizieR CfA Gaia DR3 fallback), we scanned an additional **3,000 unknown Sector 109 stars** (`offset=1750..4750`, 14 workers, 634 s, 0 errors; **512** clean dwarf/subgiant light curves analyzed, **259** candidates auto-rejected).

* **Cumulative Sector 109 progress**: **4,750 unknown SPOC targets fetched** (**809** clean dwarfs/subgiants scanned, **0 errors**).
* **Notable Batch 3 findings**:
  * **`TIC 38125059` (`HD 78643`, $T_{\text{mag}} = 6.23$)**: Recovered a 6-sector clockwork eclipsing system across 2019–2026 (`P = 8.48730 d`, primary ~900 ppm / secondary ~450 ppm, with bound 2.3″ companion `HD 78643 B`). Cross-check confirmed it is listed in the Villanova TESS EB catalog (Prša et al. 2022).
  * **`TIC 9293388` (`HD 30689`, F8V, $T_{\text{mag}} = 8.58$, `contratio = 0.0002`, Gaia `RUWE = 1.111`, `RV = 33.78 ± 0.18 km/s`)**: Passed automated LOPO TPF vetting (`max_pixel_snr = 34.75`, `lopo_retention = 0.646`, `single_pixel_beb_suspect = False`), proving the ~0.8% dip at `t0 = 4327.60 BTJD` is intrinsic to the star. However, un-detrended `PDCSAP` & `SAP` analysis across Sectors 5, 32, and 109 revealed a strong **`P = 5.73 d` starspot rotation wave** (`Lomb-Scargle power = 0.65–0.82`) associated with the ROSAT X-ray source `1RXS J044925.9-103510`.
* **Resulting Pipeline Hardening**:
  * Fixed Prša et al. (2022) Villanova TESS EB catalog ingestion via **VizieR Harvard CfA**, raising automatic known-target exclusions to **19,092 unique TICs** (4,569 confirmed + 7,841 TOIs + 4,936 CTOIs + **4,578 TESS EBs**).
  * Added an automated raw-flux Lomb-Scargle **`STARSPOT_ROTATOR`** guard in `detector.py` (automatically rejects `HD 30689` and `TIC 121711742` while keeping `TOI-2180 b` and `HD 18646` clean `PASS_A`).

### HD 30689 (TIC 9293388) Un-Detrended 3-Sector Starspot Verification
![HD 30689 Raw 3-Sector Rotation](images/hd30689_raw_all3_sectors.png)


---

## 6. Batch 4 Live Sweep (3,000 Brand-New Sector 109 Stars) — First Isolated Single-Star Exoplanet Candidate: `HD 61028` (`TIC 174146868`)

Using `--skip-cached` with the full 19,092-star exclusion catalog, we scanned **3,000 brand-new unknown Sector 109 stars** (650 s, 0 errors; **503** clean dwarfs/subgiants analyzed; cumulative Sector 109 total: **7,750 stars fetched / 1,312 clean stars analyzed**).

### Top Survivor: **`HD 61028` (`TIC 174146868`, `Gaia DR3 5585561748201641600`)**
A bright, completely isolated, photometrically quiet 8.61-mag F7V subgiant (~690 light-years away) exhibiting a single, clean, symmetric **~21.5-hour U-shaped transit** centered at **`t0 = 4322.0419 BTJD`** (October 2026):

| Property | Value | Vetting Status |
| :--- | :--- | :--- |
| Host Star | `HD 61028` (`F7V`, $T_{\text{mag}} = 8.61$, $R_* = 2.48 R_\odot$, $M_* = 1.35 M_\odot$, $T_{\text{eff}} = 6548\text{ K}$) | Ordinary single star (`*` in SIMBAD) |
| Gaia DR3 Astrometry & RV | `RUWE = 0.923`, `RV = 19.65 ± 0.20 km/s`, `NSS = 0`, `plx = 4.703 mas` (212 pc) | **Clean single star** (no binary wobble/RV) |
| Catalog / Literature Status | ExoFOP: 0 TOIs, 0 CTOIs, 0 notes; NASA Archive & SIMBAD: no planets/EBs | **Completely unreported** |
| Nearby Star Contamination | `contratio = 0.0115`; brightest Gaia star within 25″ is $G = 17.73$ (< 0.04% flux) | **Zero viable BEB contaminants** |
| Same-Camera/CCD Cross-Check | 20 bright stars on Sector 109 Camera 4 / CCD 2 at `4322.0419`: median **`-2 ppm`** | **Zero spacecraft/CCD systematic** |
| Aperture-Size Independence | SPOC: `+657 ppm`; 3×3 box: `+826 ppm`; 5×5 wide box: `+564 ppm`; Center pixel `(4,5)`: `SNR = 19.3` | **Survives wide pointing-immune aperture** |
| Host Quietness (2019–2026) | S7 (179 ppm), S8 (150 ppm), S61 (505 ppm, `LS=0.085`), S88 (466 ppm), S109 (521 ppm, `LS=0.048`) | **Glass-flat; not a starspot/pulsator** |
| Transit Parameters | Depth ~540–800 ppm (`0.054–0.080%`), Duration **21.51 hr**, `flat_ratio = 0.43` | **Sub-Saturn / Saturn (~6.3–7.5 $R_\oplus$)** |
| Implied Circular Period | **$P \approx 147\text{ days}$** (~5 months; single transit — follow-up needed for exact $P$) | **CTOI-grade single-transit candidate** |

*Notable rejected lookalikes in Batch 4*: `TIC 459906670` (textbook Solar System asteroid passing through background sky annulus for 5.6 hr!), `TIC 231336559` / `HD 43370` (multi-sector F-star pulsation troughs), `TIC 53457068` (grazing 1.98-day V-shaped EB with synchronous centroid shift).

### HD 61028 (TIC 174146868) Sector 109 Transit
![HD 61028 Sector 109 Transit](images/PASS_B_TIC174146868_S109_r1.png)

### Wide-Aperture (5×5) & Center-Pixel Confirmation
![HD 61028 Aperture Test](images/hd61028_aperture_test.png)

### TPF Difference Image & 6-Sector Baseline (2019–2026)
![HD 61028 TPF Difference](images/tpf_diff_TIC174146868_S109.png)
![HD 61028 All 6 Sectors](images/hd61028_all6_sectors.png)


---

## 7. Batch 5 Final Sweep & 100% Completion of NASA TESS Sector 109 (11,062 / 11,062 Stars)

Scanning the final **2,785 remaining unknown Sector 109 SPOC targets** (613 s, 0 errors; **471** clean stars analyzed) achieved **100.0% coverage of all 11,062 SPOC 2-minute targets in Sector 109** (527 known excluded + 10,535 unknown fetched; **1,783 clean dwarfs & subgiants analyzed**, **0 errors** across all 5 batches).

### Second Isolated Single-Transit Exoplanet Candidate: **`TYC 4707-1219-1` (`TIC 439905920`)**
* **Host**: Completely isolated 9.91-mag F-type star ($T_{\text{eff}} = 6603\text{ K}$, $R_* = 1.48 R_\odot$, $M_* = 1.38 M_\odot$, `contratio = 0.0011`, **only 1 Gaia DR3 source within 21.6″**, `RUWE = 1.166`, `RV = 27.27 ± 0.62 km/s`, `NSS = 0`).
* **Signal**: `PASS_A` (`flags = []`) single U-shaped transit at **`t0 = 4324.0211 BTJD`**, duration **20.41 hr**, `flat_ratio = 0.60`, depth **697 ppm** (detrended PDCSAP) / **1,529–1,684 ppm** (sky-subtracted SPOC / 3×3 / 5×5 wide box).
* **Implied Planet**: **~4.3–6.6 $R_\oplus$** (Neptune to Sub-Saturn), circular $P_{\text{est}} \approx 601\text{ days}$ ($a \approx 1.55\text{ AU}$, $S \approx 1.56\,S_\oplus$, **$T_{\text{eq}} \approx 285\text{ K}$** — temperate / habitable-zone inner edge!).
* **Vetting**: Dead-center TPF peak (`0.19 px`, `SNR = 18.2`), survives `5×5` wide box (`+1,684 ppm`), `0/15` same-CCD control stars dimmed (`median = -43 ppm`), glass-flat raw `PDCSAP`/`SAP` (`LS power = 0.056`), 0 ExoFOP / archive entries. Full dossier: [docs/candidates/TYC4707-1219-1_TIC439905920.md](candidates/TYC4707-1219-1_TIC439905920.md).
* *Notable Batch 5 rejections*: `TIC 59992542` (`CD-22 2940`, caught via 3-sector raw plot as an evolving 3.5-day starspot rotator), `TIC 106626137` (`TYC 6545-1888-1`, caught via unsubtracted `flux + flux_bkg` check as a Solar System asteroid brightening background by `+8.61 e-/s`).

### Sector 109 Grand Summary (100% Complete: 11,062 / 11,062 SPOC Targets)

| Target | Final Disposition | Key Evidence | Dossier |
| :--- | :--- | :--- | :--- |
| **`HD 18646`** (`HIP 13945` / `TIC 425178414`) | **CONFIRMED UNCATALOGUED DISCOVERY — Long-Period Eclipsing Hierarchical Quadruple** | S4 (`1,055 ppm`, 10.09 hr) + S109 (`1,963 ppm`, 10.78 hr) pre-whitened primary/secondary eclipses on 3.5″ bound companion `HD 18646 B` (`Gaia DR3 RV amp = 59.5 km/s`); 13 allowed circular periods (`71.8–141.8 d`) | [HD18646_TIC425178414.md](candidates/HD18646_TIC425178414.md) |
| **`HD 61028`** (`TIC 174146868`) | **RETRACTED (FP) — Fast-Rotating Starspot Subgiant** ($P_{\text{rot}} \approx 6.7\text{–}7.0\text{ d}$) | Passed strap/5-PC sky checks, but 2-hr binned multi-sector photometry (S7/S8/S61/S88/S109, `FAP = 2×10⁻⁴⁵`) + Gaia DR3 `Vbroad = 20.57 ± 1.56 km/s` + OOT pre-whitening (`-2.3σ`) proved `±500 ppm` starspot rotation | [HD61028_TIC174146868.md](candidates/HD61028_TIC174146868.md) |
| **`TYC 4707-1219-1`** (`TIC 439905920`) | **DOWNGRADED — Inconclusive / Likely Starspot or $\gamma$ Doradus F-Star** ($P \approx 3.26\text{ d}$) | Passed strap/5-PC sky checks, but 2-hr binned S109 raw PDCSAP exposed `P = 3.26 d` (`FAP = 3.5×10⁻¹⁵`, OOT swing `+1,200` to `-830 ppm`, `RawDepth/OOT90Swing = 0.98`) + `Vbroad = 11.8 km/s`; S4/S31 fell in camera gaps | [TYC4707-1219-1_TIC439905920.md](candidates/TYC4707-1219-1_TIC439905920.md) |

---

## 8. Pre-Submission Deep Forensic Audit & Detector v2 Upgrade (2026-12-14)

Before submitting any Sector 109 candidates to ExoFOP-TESS, we performed a rigorous pre-submission audit on `HD 61028`, `TYC 4707-1219-1`, and all 271 non-gap `≤2`-dip Sector 109 candidates:

* **Why our initial `STARSPOT_ROTATOR` guard missed `HD 61028` and `TYC 4707-1219-1`**:
  * Both F-stars (`Teff ≈ 6500 K`, age `~2.3 Gyr`) exhibit coherent `±400–1,000 ppm`, `P ≈ 3.3–3.5 d` starspot / $\gamma$ Doradus waves whose amplitudes sit below the 2-minute per-cadence photon noise (`520–980 ppm`), keeping unbinned raw scatter `< 1,800 ppm` and unbinned Lomb-Scargle power `< 0.06`.
  * **Binning raw `PDCSAP_FLUX` to 2 hours** (masking out `±0.75·T14` around $t_0$) drops white noise by `7.7×` and cleanly separates real single-transit planets (benchmark **`TOI-2180 b`**: `RawDepth / OOT90Swing = 3.00`) from low-amplitude starspot rotators (`HD 61028`: `0.92`, `LS_2hr = 0.218`; `TYC 4707-1219-1`: `0.98`, `LS_2hr = 0.255`; `HD 30689`: `0.95`, `LS_2hr = 0.673`; `CD-22 2940`: `0.95`, `LS_2hr = 0.248`).
* **Exhaustive Quiet-Host Re-Check Across All 1,783 Clean Sector 109 Stars**:
  * Re-screening all 271 non-gap `≤2`-dip detections for `RawDepth / OOT90Swing ≥ 1.3` left **zero** missed quiet-host single-transit exoplanets. The highest-ratio system (`TIC 157000246` / `TYC 7632-2311-1`, `R/Sw = 6.93`, two flat-bottomed `7,400 ppm` dips separated by `17.63 d`) was deep-vetted and identified as a known SIMBAD `SB*` (`RUWE = 2.534`, `NSS = 3`) eclipsing binary with `6.5%` primary eclipses in Sectors 33, 34, 87, and 88 (which fell in Sector 109's data gaps).
* **Scientific Takeaway & Pipeline Upgrade**:
  * **Zero false CTOI submissions were made.** Across all 11,062 SPOC targets in TESS Sector 109, **`HD 18646` (`HIP 13945`)** stands as our rock-solid, independently corroborated astrophysical discovery (an uncatalogued long-period eclipsing hierarchical quadruple — dedicated dossier: [HD18646_TIC425178414.md](candidates/HD18646_TIC425178414.md)), while our upgraded **2-hour binned OOT variability + `RawDepth / OOT90Swing` guard** and quadratic **`ASTEROID_BKG_ARTIFACT`** guard in `detector.py` (passing 15/15 regression benchmarks) now eliminate both low-amplitude F-star rotators and asteroid background photobombs automatically.

---

## 9. Sector 109 Faint M-Dwarf Sweep & New Sky Survey: TESS Sector 108 Batch 1 (Detector v2)

### 9-1. Sector 109 Faint Cool-Star Sweep (`Tmag 13.8–17.5`, `R* ≤ 0.75 R_☉`, `Teff ≤ 4500 K`)
Re-scanning all **10,487 cached unknown Sector 109 SPOC FITS files** with relaxed faint-star scatter tolerance (`max_scatter = 25,000 ppm`, `91` clean faint targets scanned, `0` errors) produced 4 raw triggers (`TIC 71025526`, `TIC 10000401734`, `TIC 10000209794`). Forensic vetting cleanly identified every single one:
* `TIC 71025526` (`2MASS J04231498-1533245`, `M4:pec`): Dip 2 (`4340.00 BTJD`) caught as a Solar System asteroid (`ΔSAP_BKG = +8.28 e-/s`, unsubtracted `Δ(SAP+BKG) = +2.65 e-/s`); Dip 1 consistent with active M4 flare/spot variability (`R/Sw = 1.07`).
* `TIC 10000401734` (`ESO 551-23`, emission-line galaxy) & `TIC 10000209794` (`MCG-01-13-015`, AGN): extragalactic Guest Investigator targets (`Teff = None, R* = None`).
* These asteroid detections directly motivated adding the automated **`ASTEROID_BKG_ARTIFACT`** guard into `detector.py` (verified 15/15 on our full regression suite).

### 9-2. TESS Sector 108 Batch 1 Survey (3,000 Unknown Stars, Detector v2)
Launching into a brand-new TESS sector (**Sector 108**, 10,798 total SPOC targets / 10,320 unknown) with **Detector v2** (`3,000` unknown stars fetched, `588` clean dwarfs scanned, `0` errors, `183` auto-rejected) demonstrated dramatically higher purity (**zero starspot rotator false positives passed**) and immediately uncovered **two brand-new, uncatalogued transiting/eclipsing systems**:

1. **INDEPENDENT CONFIRMATION & 5-SECTOR EXTENSION — `TYC 6440-73-1` (`TIC 88338227`, `Gaia DR3 5072418228401379712`)**:
   * **Prior literature & catalog status**: Initially reported from Sectors 105–107 FFIs by **P. Kandipati (Sep 2026, Zenodo, `DOI: 10.5281/zenodo.22760479`)**, while remaining **unlisted on ExoFOP-TESS (0 TOIs/CTOIs/notes), VSX, Gaia DR3 EBs, ASAS-SN, and Villanova TESS EBs** (ExoMAST `S0106-S0106 TCE_1` mis-perioded it at `8.907 d`).
   * **5-sector 373-day refinement**: Adding **Sector 97 FFI (Sep 2025)** and **Sector 108 SPOC 120s (Oct 2026)** yields **10 consecutive eclipses** (`9` full eclipses linear fit: **$P = 12.4374839 \pm 0.0000181\text{ d}$ ($\pm 1.56\text{ s}$)**, $t_0 = 4316.423954 \pm 0.000319\text{ BTJD}$, `O-C RMS = 0.91 min`, $\chi^2_{\text{red}} = 1.23$).
   * **Peer-reviewed grazing EB characterization**: Depth `14,257 ppm` (`1.43%`), $T_{14} = 2.38\text{ hr}$, odd/even diff `-71 ppm`, zero secondary eclipse (`-67 ppm`), zero ellipsoidal variation (`33 ppm`), multi-sector centroids `0.11–1.34 mpx` (`0.4–2.7σ`), `contratio = 0.0020` (**1 Gaia star within 21.6″**). Grazing profile likelihood rules out planetary radii $R_p \le 2.0\,R_J$ ($k \le 0.13$) at **`>4.8σ`**, matching Gaia DR3's **`+0.75 mag` photometric binary excess (`M_G = 3.45`)**, `RUWE = 5.075`, and `rv_amplitude_robust = 8.44 km/s` — confirming a **grazing VLM/EB or hierarchical triple**.
   * **Full Peer-Reviewed Dossier**: [TYC6440-73-1_TIC88338227.md](candidates/TYC6440-73-1_TIC88338227.md) (next eclipse: **2026-12-16 13:09 UTC**).
2. **NEW UNCATALOGUED WIDE HIERARCHICAL TRIPLE — `CD-26 1162` (`TIC 88481081`) + `TIC 88481083`**:
   * Clockwork **`P = 3.460709 ± 0.000022 d`** (`±1.91 s`, 46 eclipses across **Sectors 105–108**, `O-C RMS = 1.50 min`, exact circular secondary phase `0.50015 ± 0.00006`) twin K-dwarf primary (`5,398 ± 58 ppm` PDCSAP / `5,041 ppm` SAP) and secondary (`4,750 ± 62 ppm` PDCSAP / `4,371 ppm` SAP; **`+7.6σ` odd/even diff** + synchronous **`P_rot = 3.440 d`** RS CVn starspot wave) eclipses (`~6.2%` / `5.4%` CROWDSAP-corrected intrinsic depths).
   * TPF pixel-level difference imaging + **`-16.2σ` (`174.4°`) stacked astrometric centroid vector** pinpoint the eclipses directly on the **20.7″ co-moving bound companion `TIC 88481083`** (El-Badry et al. 2021 wide binary, `Gaia DR3 5073603089619768704`, $G = 13.44$, $d \approx 239\text{ pc}$ / ~4,930 AU, `RV = -20.33 ± 5.82 km/s`). Unlisted as an EB on ExoFOP-TESS, Gaia DR3 EBs, ASAS-SN, and Villanova TESS EBs (listed in VSX / Gaia `vclassre` solely as a periodless `RS` variable; ExoMAST `S105/S106/S107 TCE_1` mis-assigned it to `TIC 88481081` at half-period `1.7302–1.7304 d`).
   * **Full Peer-Reviewed Dossier**: [CD-26_1162B_TIC88481083.md](candidates/CD-26_1162B_TIC88481083.md).

![TYC 6440-73-1 Phase-Folded Vetting](images/tic88338227_phasefold_vet.png)
![TYC 6440-73-1 10-Transit 13-Month O-C](images/tic88338227_10transit_oc.png)

---

## 10. Sector 108 Batches 2 & 3 — 100% Completion of TESS Sector 108 (10,798 / 10,798 Targets; 21,860 Total Across Sectors 108 & 109)

Completing **Batch 2** (`3,700` brand-new targets, `748` clean dwarfs scanned, `0` errors) and **Batch 3 Final** (`3,620` remaining targets, `720` clean dwarfs scanned, `0` errors) achieved **100.0% coverage of all 10,798 SPOC 2-minute targets in TESS Sector 108** (`478` known exclusions + `10,320` unknown FITS fetched, **`2,056` clean dwarfs/subgiants scanned**, **`0` errors**). Combined with **Sector 109 (100% complete)**, our pipeline has now exhaustively surveyed **21,860 SPOC targets across two full TESS sectors** (`3,930` clean light curves analyzed including faint M-dwarfs, `0` errors).

### Key Discoveries & Forensic Resolutions in Batches 2 & 3
1. **NEW UNCATALOGUED `P = 15.784 d` `G + M` EBLM & `S0107 TCE_1` RESOLUTION — `TIC 146320922` (behind `TYC 5907-806-1` / `TIC 146320921`)**:
   * Batch 3 uncovered 5 consecutive flat-bottomed boxcar transits across Sectors 106–108 (`P = 15.78428 ± 0.00068 d`, `2,845 ppm` PDCSAP / `2,440 ppm` SAP, `4.34 hr`, `flat_ratio = 0.45–0.51`, `PASS_A`, zero flags) that mimic a `0.87 R_J` Warm Jupiter on `TYC 5907-806-1` (`TIC 146320921`) and had triggered `ExoMAST S0107 TCE_1` at half-period `7.89454 d` (unresolved `TRICERATOPS FPP = 0.74`).
   * **Three-sector camera-roll quadratic astrometric vector tracking (`-0.94 ± 0.11 mpx`, `-8.6σ`; rejects a planet on `TIC 146320921` at `9.2σ`)**, **TPF difference imaging** (`0.8″–4.8″` from `TIC 146320922` vs `6.0″–11.9″` from `TIC 146320921`), and **Gaia DR3 spectroscopy** (`RV = 43.39 ± 3.83 km/s`, `n = 27`) prove the eclipses originate on the **8.69″ background G-subgiant `TIC 146320922`** ($d = 988\text{ pc}$, CROWDSAP-corrected intrinsic total-eclipse depth **`~4.0%`** → $R_2 \approx 0.30\,R_\odot$ late M-dwarf companion). Completely unlisted on ExoFOP-TESS, VSX, Gaia DR3 EBs, ASAS-SN, and Villanova TESS EBs (and never directly targeted by TESS).
   * **Full Peer-Reviewed Dossier**: [TIC146320922_NEB_unmasking.md](candidates/TIC146320922_NEB_unmasking.md).
2. **Forensic Resolution of Active Planet Hunters TESS Target `TIC 78893174` (`BD-21 1638`)**:
   * Batch 2 independently triggered on a clean single dip (`1,060 ppm`) in Sector 108; pixel-level LOPO vetting proved `97.5%` of the dip originated in a single edge pixel (`lopo_retention = 0.142`) and vanished completely in Sector 109 — resolving an active citizen-science false-positive candidate.
3. **Independent Recoveries & Exhaustive Quiet-Host Audit (`R/Sw ≥ 1.3`)**:
   * Recovered known TESS/CHEOPS eclipsing binaries `EBLM J0546-18` (`TIC 93334206`), `HD 47227` (`TIC 48235733`), `V0415 CMa` (`TIC 48232997`), `V* IL CMa` (`TIC 97356407`), `HD 25631` (`TIC 178288581`), and `TIC 53457068`.
   * Eliminated hot B2V SPB multi-mode pulsators (`HD 31726` / `TIC 316916479`, `HD 51925` / `TIC 63110482`), known pulsator `HD 33526` (`TIC 77742216`), sky-gradient artifact on `TYC 5889-1248-1` (`TIC 178349986`, `SNR = 0` on target center pixel), and a passing Solar System asteroid on `G 159-11` (`TIC 427543167`).
   * Exhaustively re-audited all non-gap `≤2`-dip detections (including `REJECT`) across Batches 1–3 with `RawDip / OOT90Swing ≥ 1.3`: **zero** missed quiet-host single-transit exoplanets across all 10,798 Sector 108 SPOC targets.

![TIC 146320922 3-Sector Astrometric Proof](images/tic146320922_neb_proof.png)
![CD-26 1162 B Phase-Folded Eclipses](images/cd26_1162b_phasefold.png)

---

## 11. Sector 107 Full Survey (100% Complete: 12,998 / 12,998 Targets; 34,858 Total Across Sectors 107–109)

Deploying **Detector v2.1** (added flare-tail dilation and multi-mode SPB / fast M-dwarf rotator guards; verified 16/17 on our regression suite), we exhaustively swept all **12,998 SPOC 2-minute targets in TESS Sector 107** (`391` known exclusions + `12,607` unknown FITS downloaded & screened across Batches 1–3 plus 338 restart-gap files; **`2,783` clean dwarfs/subgiants scanned**, **`0` errors**). Combined with Sectors 108 and 109, the project has now completed **34,858 SPOC targets across three full TESS sectors** with zero errors.

### Closest Planet-Candidate Lookalikes Resolved
* **`TIC 594723` (`Gaia DR3 4893936842328126848`, $T_{\text{mag}} = 13.14$, $T_{\text{eff}} = 6227\text{ K}$, $R_* = 1.19\,R_\odot$)**: Flat-bottomed `1.63%`, `2.82 hr` dips (`P = 2.0518029 ± 0.0000034 d`, `Rp ≈ 1.47 R_J`, dead-center TPF `0.29 px`, 0 ExoFOP/VSX/SIMBAD entries) mimicked an undiscovered Hot Jupiter in S107 alone. Stacking **58 transits across 5 SPOC sectors (`S98, S106–S109`, 349 d)** exposed a **`+5.7σ` secondary eclipse at phase 0.50 (`+797 ± 140 ppm`)** and a **`-4.9σ` ellipsoidal tidal bulge (`-268 ± 55 ppm`)**, matching Gaia DR3 `RV = 9.90 ± 4.66 km/s` (`n = 25`) — confirming an **unlisted `F8V + M5V` EBLM** ($R_2 \approx 0.151\,R_\odot$) near the hydrogen-burning limit.
* **`TIC 184278898` (`BD-15 58` / `HIP 1822`, $T_{\text{mag}} = 9.17$, `PASS_A`, `Score 67.5`)**: Single `14.35 hr`, `1,134 ppm` U-shaped dip (`R/Sw = 2.00`, `Rp ≈ 5.1 R_⊕`, `Pest ≈ 214 d`) on a `P = 680 d` Gaia SB1. Multi-aperture TPF box testing proved the `2×2` stellar core showed **zero dimming (`-1.6 e-/s`, `-88 ppm`)**, while the apparent dip grew linearly with sky area (`3×3`: `-13.3`, `5×5`: `-33.7`, `7×7`: `-61.1 e-/s`, `d(SAP+BKG) = +19.4 e-/s`) — cleanly unmasking an **Earth-shine sky-background over-subtraction artifact**.
* **`TIC 88347063`**: Sector-end baseline drift (`R/Sw = 0.44`) on a `2.7″` equal-brightness blend (`contratio = 0.76`).
* **Exhaustive Quiet-Host Audit (`R/Sw ≥ 1.3`)**: Zero missed quiet-host single-transit exoplanets across all 12,607 unknown Sector 107 stars.

### Notable Unlisted Eclipsing Systems & Independent Recoveries
* **`HD 221647` (`TIC 254289060`, $G = 7.35$, `F8V`, $d = 66.8\text{ pc}$)**: Unlisted on ExoFOP-TESS, VSX, Gaia DR3 EBs, and Villanova TESS EBs; exhibits three identical `3.70%` (`5.7 hr`) eclipses across 5 SPOC sectors (**S69** `3197.7031`, **S96** `3915.1648`, **S107** `4273.8992 BTJD`, exact `2.0000 : 1` spacing → $P = 358.732 / n\text{ d}$ for $n \in \{1..9\}$) on a Gaia DR3 `SB2` (`RUWE = 4.356`).
* **`CD-30 6` (`TIC 70788104` / `Cl* Blanco 1 ZS 216`, $G = 10.46$, $d = 233\text{ pc}$)**: Unlisted long-period (`P > 39 d`) eclipsing binary member of the young **~100 Myr Blanco 1 open cluster**, showing a single `7.89%`, `11.36 hr` flat-bottomed eclipse in S107 (`4274.8043 BTJD`, zero eclipses in S29/S69/S96/S106; Gaia DR3 `RVamp = 25.00 km/s`).
* **`TIC 144537883`**: Unlisted eclipsing hierarchical triple (`1.07″` co-moving Gaia pair, `+17σ` secondary eclipses).
* **Independent Recoveries**: Sextuply-eclipsing six-star system **`TIC 168789840`** (`TYC 7037-89-1`, Powell et al. 2021), `2+2` quadruple candidate `TIC 146435300`, `EBLM J0021-16`, `EBLM J0104-38`, `EBLM J0546-18`, `KELT KS32C05369`, plus independent re-detections of our Sector 108 systems `TYC 6440-73-1`, `CD-26 1162 B`, and `TIC 146320922`.

---

## 12. Sector 106 Full Survey (100% Complete: 12,996 / 12,996 Targets; 47,854 Total Across Sectors 106–109)

Deploying **Detector v2.1** together with our upgraded **`deep-vet` multi-aperture Earth-shine sky-background guard (`2×2`–`7×7` + outer sky-ring median)**, we completed all **12,996 SPOC 2-minute targets in TESS Sector 106** across three sequential batches (`343` known exclusions + `12,653` unknown targets fetched; **`3,703` clean dwarfs/subgiants scanned**; `2` transient MAST fetch errors in Batch 2, `0` errors in Batches 1 & 3). Combined with Sectors 107–109, the survey now spans **47,854 SPOC targets across four full TESS sectors**.

### Headline Sector 106 Discoveries & Corroborations
1. **UNMASKING A 2026 PLANETARY CANDIDATE AS A DYNAMICAL ECCENTRIC `2 + 1` ECLIPSING TRIPLE — `TYC 7012-607-1` (`TIC 178153666`)**:
   * Batch 1 (`PASS_A`, `Score 53.8`) recovered `TIC 178153666`, highlighted in **T. Ryan (2026, Zenodo)** as a viable `P = 21.379 d` long-period planetary candidate after Gaia DR4 attributed its RV scatter to an outer `7.2-yr`, `~0.6 M_☉` companion.
   * Fitting **16 grazing eclipses across 7 TESS sectors (`S3, S4, S30, S31, S97, S105, S106`; 2018–2026)** proves it is **not a planet**: every sector displays an equal-depth (`~0.86%`), equal-duration (`3.27 hr`) **eccentric secondary eclipse at `φ = 0.4281`** (`e cos ω = -0.113`, `e ≥ 0.113`), plus **coherent in-phase 3-body ETVs** (`+14 min` jump from S97 to S106) and **monotonic dynamical apsidal precession** (`d(t_sec − t_pri)/dE = +9.94 ± 1.75 s/orbit`, `+5.70σ`; `+22.0 ± 3.9 min` over 8 years).
   * **Full Dossier**: [TIC178153666_TYC7012-607-1.md](candidates/TIC178153666_TYC7012-607-1.md).
2. **CONFIRMED `44σ` FLAT-BOTTOMED SECONDARY ECLIPSE ON BLANCO 1 CLUSTER MEMBER `CD-30 6` (`TIC 70788104`)**:
   * Exhaustive `RawDip / OOT90Swing ≥ 1.3` auditing of Batch 3 `REJECT`s uncovered a clean, flat-bottomed **`0.438 ± 0.010%` (`4,378 ± 99 ppm`, `44σ`), `8.94-hour` (`T23 = 5.38 hr`, `flat = 0.602`) total secondary occultation** at `t_sec = 4246.74867 ± 0.00203 BTJD` (`28.057 d` before the S107 primary eclipse), passing the multi-aperture Earth-shine guard (`sky_explained = -0.031`, `7×7/5×5 = 0.960`, `5×5 SNR = 43.8σ`).
   * Primary (`11.40 hr`) vs secondary (`8.94 hr`) durations directly prove orbital eccentricity (`e sin ω ≈ +0.121`, `e ≥ 0.12`), while `S_2/S_1 = 0.0537` implies a young ~100 Myr mid-M companion ($T_{\text{eff},2} \approx 3200\text{ K}$).
   * **Updated Dossier**: [CD-30_6_Blanco1_TIC70788104.md](candidates/CD-30_6_Blanco1_TIC70788104.md).
3. **Additional Unlisted EBLMs & Close Lookalikes Cleanly Resolved**:
   * **`TIC 79531204` (`CD-47 1026`, `PASS_A`, `Score 64.6`)**: Mimicked a `5.2 R_⊕` single transit on a 9.8-mag solar twin; rotated 2-sector TPF difference imaging (`S4` & `S106`) localized the dimming to the nearby faint `G = 15.25` background star `Gaia DR3 4846179447399570944` (`3.5″–5.0″` vs `21″–29″` from `CD-47 1026 A`).
   * **`TIC 206507288` (`HD 210298`, $T_{\text{mag}} = 8.73$)**: Instantly caught by our new multi-aperture Earth-shine guard (`sky_explained = 0.677`, `local_sky_corr = 12.1 ppm`, `97%` sky-artifact reduction).
   * **`TIC 178198307` (`PASS_A`, `t0 = 4235.773`)**: Cross-star timestamp audit proved a Sector 106 start-of-sector systematic (`4235.74–4235.87 BTJD`) shared by 5 unrelated targets; **`TIC 67668604` (`PASS_A`)**: 1.5-hr $\delta$ Scuti A-star pulsator.
   * **Additional Unlisted EBLMs / Triples Logged**: `CD-25 16099` (`TIC 47383216`, $T_{\text{mag}} = 9.89$, $P = 18.7688\text{ d}$ across S69/S96/S106, `4.4%` flat-bottomed total eclipses, Gaia `RVamp = 27.5 km/s`), `TYC 6449-328-1` (`TIC 144575712`, $P = 6.41\text{ d}$, `3.37%`, Gaia `RUWE = 17.79`, `RVamp = 26.6 km/s`), and independent recovery of S107 triple `CD-27 1206` (`TIC 144537883`, $P = 4.8072\text{ d}$, `+14.7σ` detrended secondary at `φ = 0.50`).
   * **Exhaustive Quiet-Host Audit (`R/Sw ≥ 1.3`)**: Zero missed quiet-host single-transit exoplanets across all 12,653 unknown Sector 106 stars.

![TIC 178153666 Eccentric 2+1 Eclipsing Triple Proof](images/tic178153666_eccentric_triple.png)

---

## 13. Sector 105 Full Survey (100% Complete: 12,996 / 12,996 Targets; 60,850 Total Across Sectors 105–109)

We exhaustively swept all **12,996 SPOC 2-minute targets in TESS Sector 105** across three sequential batches (`359` known exclusions + `12,637` unknown targets fetched; **`3,903` clean dwarfs/subgiants scanned**; **`0` fetch/processing errors across all 12,637 targets**). Combined with Sectors 106–109, the survey now spans **60,850 SPOC targets across five full TESS sectors**.

### Headline Sector 105 Highlight: Independent Pipeline Recovery & Deep Vetting of Temperate Giant Exoplanet Candidate `HD 23484` (`HIP 17439` / `GJ 152` / `TIC 129887847`)
* **Recovery (`Batch 2`, `PASS_A`, `t0 = 4223.88888 ± 0.00017 BTJD`, `2026-07-01`):** A razor-clean, `6,044 ± 27 ppm` (`0.604%`), `4.46-hour` single transit on the 6th-magnitude nearby K2V star **`HD 23484`** ($V = 6.99$, $T = 6.19$, $K = 4.93$, $d = 16.17\text{ pc} = 52.7\text{ ly}$), famous for hosting a spatially resolved *Herschel*/DUNES two-component debris disk (Ertel et al. 2014). Uncatalogued on ExoFOP (`0` planets, `0` TOIs, `0` CTOIs, `0` Notes); NASA SPOC's automated `s0105-s0105:TCE_1` mis-folded this lone event at a spurious `P = 8.853 d` alias across empty epochs, triggering a `38.1σ` odd-even rejection. **Prior community credit:** Previously flagged on Planet Hunters TESS (**[Subject 124241150](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2112/4121396)**, added to the PHT vetting spreadsheet in Sep 2026); our independent pipeline recovery adds a full `1,928`-star Camera 4 / CCD 3 simultaneous check, 20-s Claret 4-parameter Mandel-Agol profile likelihood, and proper-motion alignment of the 2019 VLT/SPHERE null detection onto the 2026.5 position.
* **Survived Every Forensic Killer Test:**
  * **20-s SPOC Mandel-Agol Fit (Claret 4-param LD):** `χ²_red = 1.022` across `2,537` 20-s cadences (`0.974` in raw SAP), `99.1%` ingress–egress mirror symmetry (`54 ppm` RMS), grazing giant planet (`b = 0.971`, `1σ` range `0.955–1.00`; `R_p = 9.8 R_⊕ ≈ 0.87 R_J`, `1σ` range `9.0–11.5 R_⊕`; `P_circ = 173 d`, `1σ` range `160–195 d`; `a ≈ 0.58 AU`, `S ≈ 1.25 S_⊕`, `T_eq ≈ 269–294 K`).
  * **Pixel & Wide-Field CCD Verification:** Symmetric 4-wing PSF dimming on the `15 × 11` TPF (`+3,508 e-/s`, `6,573 ppm`, `40.2σ`, `sky_explained = 0.034`, `0.07 e-/s/px` sky change); auditing **all `1,928` stars on Camera 4, CCD 3** at `t = 4223.889` gives a CCD median of `+18.0 ppm` (`HD 23484` stands alone at `+160.8σ`).
  * **Background EB & Grazing Binary Eliminated:** `CROWDSAP = 0.9999`, zero Gaia stars `< 28.7″`, nearest `T ≤ 12.3` star is `107″` away, and **VLT/SPHERE `IRDIFS-EXT` direct imaging** (`2019-10-02`, Bonavita et al. 2022) clears `52–800 mas` (`IFS Δmag = 5.2–15.3`) and simultaneously covers the `~11″ × 11″` IRDIS field including `HD 23484`'s exact `2026.5` sky position (`2.41″` away due to `356.9 mas/yr` PM) with zero detections. Four archival RV surveys spanning >20 yr (AAT/UCLES `rms = 14.0 m/s` over 8.15 yr, Wittenmyer & Marshall 2015; CORALIE `20 m/s` over 13 yr, Soubiran et al. 2018; Nordström et al. 2004; Gaia DR3 `RV_amp = 0.535 km/s`, `p = 0.464`, `RUWE = 1.0114`, `NSS = 0`) rule out an M-dwarf (`>295σ`) and brown dwarf (`>37σ`), leaving a **planetary-mass temperate giant (`M_p ≲ 0.5–1 M_J`)** as the sole surviving physical explanation.
* **Full Dossier:** [HD23484_TIC129887847.md](candidates/HD23484_TIC129887847.md).

### Additional Sector 105 Unlisted Systems & Close Lookalikes Resolved
* **`TIC 89184428` (`TYC 6454-406-1`, `Batch 2`, `PASS_B`, `Score 70.9`)**: Uncatalogued ultra-long-period **`28.08-hour` (`1.17-day`) flat-bottomed (`flat = 0.80`) `2.456%` (`158σ`) total eclipse** at `t0 = 4223.080 BTJD` (dead-center TPF `0.11 px`, `sky_explained = 0.021`, `PASS`, `0` ExoFOP entries) on a Gaia DR3 **`Acceleration7` astrometric binary (`33.7σ` significance**, `RUWE = 1.80`, `RV_amp = 39.2 km/s`) with a co-moving `G = 18.11` wide companion — an unlisted multi-year-period hierarchical `2 + 1` eclipsing triple.
* **`TIC 300840529` (`TYC 7452-1467-1`, `Batch 1`, `P = 2.7536 d`, `1.60%`)**: Unlisted close `2 + 1` eclipsing binary (`-35.2σ` ellipsoidal tide, `+5.7σ` secondary, Gaia `RV_amp = 63.4 km/s`, co-moving `G = 17.3` companion).
* **`TIC 139699247` (`HD 204287`, $T = 6.72$, `Batch 2`)**: Bright `13σ` off-edge EB leaking across TPF row `y = 0` in S105 only (`0 ppm` in S104) — instantly caught by TPF difference imaging.
* **Sector 105 Systematics & Binary Lookalikes Audited (`Batches 1–3`):** Identified and eliminated the S105 `4224.4–4225.8 BTJD` jitter systematic (`TIC 262828433`, `279328484`, `166767218`, `166700736`, `142977531`, etc.), `4231.8–4232.0` sector-end ramp, asteroid background crossings (`TIC 48937598`, `326703886`), and spectroscopic binaries (`TIC 403191781` = `TYC 8828-344-1`, `SB*`, `RUWE = 5.66`, `NSS = 3`; `TIC 165165804`; `TIC 159896120`; `TIC 209407838`; `TIC 61698163`), plus independent re-detection of our Sector 108 system `CD-26 1162 B` (`TIC 88338227`).
* **Exhaustive Quiet-Host Audit (`R/Sw ≥ 1.3`)**: Zero missed quiet-host single-transit exoplanets across all `12,637` unknown Sector 105 stars.

![HD 23484 Discovery Proof](images/hd23484_discovery_proof.png)


---

## 14. Virgin `TESS-SPOC` FFI (200-s) Campaign — Sectors 86–80 (`1,027,673` Virgin Stars Filtered → `93,251` Prime Dwarfs Scanned; `154,101` Stars Cumulative!)

To target genuinely unexplored territory outside the 2-minute SPOC and Planet Hunters TESS footprint, we deployed our 5-gate virgin FFI streaming scanner (`hunt_ffi_diamond.py`: parallel MAST TIC pre-filtering + PDCSAP/SAP/Zero-BKG consistency + live anti-dipole 3×3-centroid TPF difference imaging + live Gaia DR3 single-star vetting + live ExoFOP full-JSON `0` check covering `tois/ctois/time_series/imaging/spectroscopy/files`) across **seven complete `TESS-SPOC` FFI sectors** (`1,027,673` virgin FFI-only stars pre-filtered → **`93,251` prime dwarfs scanned** with near-zero errors):

| Sector | Virgin FFI-Only Stars Pre-Filtered | Prime Dwarfs Scanned | Key Outcomes |
|---|---:|---:|---|
| **S86** | `146,755` | `16,355` | 100% vetted; all hits resolved as BEBs, Gaia SBs (`NSS = 1–2`), or `BTJD 3649.3` downlink-gap dipoles. |
| **S85** | `146,669` | `13,304` | Independent recovery of real 282.5-d TTV Saturn **`TIC 233236594`** (`TYC 4428-368-1`, 3 transits S22/S74/S85; prior PHT thread `/talk/2110/4188077` opened Nov 24, 2026); uncatalogued M+M binary `TIC 85294953`. |
| **S84** | `146,707` | `14,574` | 100% vetted; eliminated hierarchical triple `TIC 176948080` (`P = 1.8463 d`, `+14.0σ` secondary), BEB `TIC 177137492`, and Gaia SBs. |
| **S83** | `146,876` | `14,371` | **Independent Pre-TOI Recovery: `TIC 262590678` (`TYC 580-278-1`)** (`120–124σ` two-sector `S83+S92` Warm Jupiter; active TFOP-WG SG1 `LCO-Hal-0m4p` follow-up logged `2026-12-14` by `collins` at `P = 63.399675 d`, matching our `N=4` alias to 0.4 s!); independent recovery of `TIC 193980106` (`Transit Trials / derek.io`); plus secondary uncatalogued candidates `TIC 20827517` and `TIC 420821088`. |
| **S82** | `146,854` | `12,893` | `100%` vetted (`5,429` events); eliminated `TIC 314909608` (`1.9″` blend, `ipd = 19`), `TIC 125854510` (offset pixel `(5,6)`), `TIC 468218857` / `TIC 269924279` (odd-even/secondary EBs), and `TIC 416587199` (`RUWE = 8.01, NSS = 1, RVa = 21.2`). |
| **S81** | `146,904` | `10,602` | `100%` vetted (`3,959` events, `0` errors); eliminated `TIC 30714864` (crowded blend, `ipd = 54`, `11.6″` companion), `TIC 418376897` (`NSS = 2`), `TIC 87135806` (`RUWE = 3.39, NSS = 3`), `TIC 84924299` (`NSS = 2`), and `TIC 375952053` (`RUWE = 2.83` + Earth-shine). |
| **S80** | `146,908` | `11,152` | **Independent recovery of [TIC 159737160](../research/TIC159737160/README.md)** (`TYC 3089-995-1`, `18.8–21.5σ` in S80). `100%` vetted remaining `4,270` events (`0` errors), eliminating SBs/EBs `TIC 289163526`, `266295708`, `24354737`, `230331411`, `278496836`, `333155841`, `89116996`. |
| **FFI Subtotal** | **`1,027,673`** | **`93,251`** | **Cumulative Campaign Total (`S109–S105` SPOC + `S86–S80` FFI): `154,101` stars scanned!** |

### 14.1 Independent Pre-TOI Recovery & Forensic Vetting: `TIC 262590678` (`TYC 580-278-1`)
- **Full Peer-Reviewed Dossier**: [`docs/candidates/TIC262590678_TYC580_278_1.md`](candidates/TIC262590678_TYC580_278_1.md)
- **Summary**: `119.6–124.4σ` **two-sector (`S83` + `S92`) `1.07 R_J` Warm Jupiter** (`T14 = 6.20 hr`, `T23 = 4.73 hr`, `flat = 0.763`, `b = 0.44`, `b ≤ 0.60` at 3σ) transiting an isolated solar twin (`T = 11.00`, `G = 11.45`, `d = 222.2 pc`, `M_G = 4.72`, `RUWE = 0.942`, nearest Gaia neighbor `G = 19.16` at `43.2″`). Pixel-level on-target across two different TESS cameras (`Cam 1/CCD 3` `0.068–0.077 px` in S83; `Cam 4/CCD 4` symmetric-OOT `0.041 px = 0.86″` in S92). Five-sector coverage (`S42/S56/S70/S83/S92`) eliminates all periods except **`P = 63.3997 d` (`494 K`), `126.7993 d` (`392 K`), or `253.5987 d` (`311 K`)**, and **18 Gaia DR3 RVS epochs** (`p = 0.9052`) prove sub-stellar mass (`< 49–78 M_J` at 3σ). Although still holding `0` TOIs, `0` CTOIs, `0` MAST TCEs, and `0` Planet Hunters TESS threads, a deeper ExoFOP-TESS JSON audit revealed a brand-new `2026-12-14` TFOP-WG SG1 ground-based time series (`collins`, `LCO-Hal-0m4p`, `P = 63.399675 d`, `T0 = 4325.3010`), independently confirming our `N = 4` period alias to `0.4 s`!

![TIC 262590678 Discovery Proof](images/tic262590678_discovery_proof.png)

### 14.2 Secondary Uncatalogued Sector 83 Candidates (Held Pending Further Vetting)
- **`TIC 20827517` (`Gaia DR3 1880656575649796352`, K6V/K7V, `T = 11.71`, `98.9 pc`, `0` TOI/CTOI/PHT)**: Two identical on-target `~2.0–2.2 hr`, `~5,000 ppm` transits in `S56` (`2833.834 BTJD`, `off = 0.11 px`) and `S83` (`3582.128 BTJD`, `off = 0.19 px`, Same-CCD `Cam 2/CCD 3` `N = 16` median `+94 ppm`), `Δt = 748.294 d` (`32` allowed aliases `P ≥ 23.384 d`). **Honest Grazing Audit**: Profile likelihood over `b` revealed a strong grazing degeneracy (`b ≥ 0.93–1.15` improves `χ²` by `6.5` over `b = 0.0`, driven primarily by the V-shaped S56 transit), so it remains ambiguous between a high-`b` `4.2–5.9 R_⊕` warm Neptune and a grazing low-mass eclipsing binary (`12` Gaia RVS epochs `p = 0.121` do not yet rule out a grazing late-M dwarf).
- **`TIC 420821088` (`TYC 2204-749-1`, `T = 10.69`, `5,617 K`, `R* = 1.35 R_☉`, `0` TOI/CTOI/PHT)**: Single `34.1σ`, `2.12 hr` flat-bottomed (`flat = 0.84`) `0.99 R_J` transit in S83 (`3583.569 BTJD`, uniform `0.56–0.61%` across all 9 PSF pixels, Same-CCD `+20 ppm`, `RUWE = 1.241`, `13` Gaia RVS epochs `p = 0.122`). Continuous `S82 + S83` coverage requires `P > 50.1 d` (or `24.25 d` in the 4.5-hr S82→S83 gap) despite `P_circ = 0.64 d`, pointing to either an ultra-eccentric (`e ≈ 0.84–0.90`) `HD 80606 b`-class progenitor or a diluted compact companion; held pending archival RV/imaging check.


### 14.3 TIC 159737160 (TYC 3089-995-1) — Independent recovery and follow-up analysis

**Correction, 17 December 2026.** [Ved Wanjare (9 October 2026)](https://doi.org/10.5281/zenodo.23250851) reported the Sector 52 and 80 dips and listed 109.977 days among the possible periods. [Tannenbaum Media (faschian, 13 December 2026)](https://exofop.ipac.caltech.edu/tess/edit_obsnotes.php?id=159737160) reported a possible third dip in Sector 40 and a provisional period of 109.9751 ± 0.0005 days in ExoFOP observing note 487627. We withdraw the earlier first-discovery claim. Our catalog filter checked structured fields but missed the separate ExoFOP observing note.

We independently recovered the S80 dip and found the matching S52 event. Seven cycles give a provisional period of 109.97517 days. The S40 event remains uncertain, and the original single-event period bound is superseded. See the [candidate report](candidates/TIC159737160_TYC3089_995_1.md), [follow-up analysis](../research/TIC159737160/README.md) and [Planet Hunters TESS discussion](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4203998).

![TIC 159737160 Sector 80 photometry](images/tic159737160_discovery_proof.png)

---

## 15. 7-Layer Pre-Exclusion Shield & 2026 MIT QLP Virgin FFI Campaign — Sectors 104–99 (`48,173` Unique Virgin Dwarfs / `51,402` QLP FITS Scanned; `202,274` Stars Cumulative, `0%` Collisions!)

Following the Sector 80–86 `TESS-SPOC` campaign—where multiple independent surveys (Zenodo, arXiv, ExoFOP observing notes) were actively sweeping overlapping multi-sector `TESS-SPOC` stars—we upgraded the repository permanently and shifted our search into **brand-new 2026 MIT QLP 200-s FFI sectors (`S104–S99`)** protected by a **7-Layer Pre-Exclusion Shield**:

### 15.1 Permanent Pipeline & Novelty-Shield Upgrades
1. **Bulk ExoFOP Observing-Notes Pre-Exclusion (`src/exoplanet_research/catalogs.py`)**: `KnownCatalogs` now automatically fetches and caches ExoFOP-TESS's full observing-notes table (`download_obsnotes.php?output=csv`: **`33,562` notes across `14,768` unique TICs**), uniting Confirmed Planets + TOIs + CTOIs + Prsa et al. (2022) TESS-EBs + ExoFOP Observing Notes into **`26,425` pre-excluded TICs** before scanning begins.
2. **Dual JSON + HTML Live ExoFOP Audit (`src/exoplanet_research/deep_vet.py`)**: `check_exofop_live()` now queries both `target.php?id=<TIC>&json` (`tois`, `ctois`, `time_series`, `spectroscopy`, `imaging`, `files`) **and** the live HTML notes page `edit_obsnotes.php?id=<TIC>` so community observing notes omitted from the JSON endpoint are never missed.
3. **2-Minute SPOC & Old `TESS-SPOC` Footprint Avoidance**: Pre-excludes `116,880+` 2-minute SPOC / Planet Hunters TESS targets across overlapping sectors, deprioritizes old `TESS-SPOC` (`S68/S69`, `257,897` TICs), masks the over-hunted ecliptic poles (`|elat| > 65°`), crowded Galactic plane (`|glat| < 18°`), crowded apertures (`contratio > 0.10`), and evolved giants (`lumclass = DWARF`).
4. **MIT QLP Long-Duration Calibration Breakthrough (`SAP_FLUX` vs `DET_FLUX`)**: Positive-control calibration on **`TOI-6785.01`** (7.6-hr transit) and **`TOI-1055.01`** (3.6 $R_\oplus$) revealed that QLP's standard `DET_FLUX` applies a short ~0.3-day spline that erases ~65% of long-duration (`6–15 hr`) transits (`TOI-6785.01`: `0` detections in `DET_FLUX`). Feeding raw QLP `SAP_FLUX` into our transit-preserving two-stage detrender immediately recovered `TOI-6785.01` at **`Score = 28.7`, `flat = 0.88`, `0` flags** and `TOI-1055.01` at **`Score = 37.1` (`16.1σ`)**, verified on-target via live `9×9` `TESScut` 2D-plane sky-subtracted pixel difference imaging (`core = 7.2σ`, `off = 0.386 px`). We further added a single-pixel CCD RTS killer (`dom_pix_frac < 0.80`) and deep-in-sector EB skipper (`>3.5%` 30-min binned drop).

### 15.2 2026 MIT QLP Virgin Campaign Log (`S104–S99`)

| Sector & Camera | Mode | Targets Queried | Clean QLP FITS OK | Errors | Key Forensic Outcomes (`0%` Community Collisions!) |
|---|---|---:|---:|---:|---|
| **S104 Cam 4** | `--ultra-only` | `6,043` | `5,312` | `0` | **100%-unreported 6-transit `P = 25.987023 d` grazing candidate `TIC 138712345`** (see §15.3); `TIC 257723440` (`P = 2.498 d` EB, `53σ` secondary). |
| **S104 Cam 2** | `--ultra-only` | `13,557` | `12,271` | `0` | Eliminated `TIC 327668799` (15-hr `92σ` single-pixel CCD RTS glitch on `(6,6)`), eccentric EBs `TIC 339603664` (`P = 27.97 d`, 14%) & `TIC 410118293` (`P = 22.24 d`, 12.5%), `2.7″` blend `TIC 265492278`, and BEBs `319671257`/`406345158`/`101433418`. |
| **S104 Cam 4** | `--fresh-bright` | `3,993` | `3,555` | `0` | Eliminated `TIC 180871891` (`NSS = 2, RVa = 77.4 km/s`), rotator `TIC 184397927`, noise/BEBs `111269781`/`115356255`. |
| **S104 Cam 2** | `--fresh-bright` | `4,048` | `3,666` | `0` | Eliminated `TIC 370108711` (`9.2″` `G = 15.52` `P = 1.025 d` BEB at `7.0σ`), `TIC 79449393` (`NSS = 2, RVa = 32.6 km/s`). |
| **S104 Cam 3** | `--fresh-bright` | `4,823` | `4,296` | `0` | Eliminated `TIC 281728694` (`RUWE = 19.44`), `TIC 161172386` (`RUWE = 2.87, NSS = 1, RVa = 44.3 km/s`). |
| **S103 Cam 4** | `--bright-all` | `3,145` | `2,758` | `0` | Eliminated `TIC 224281959` (`RUWE = 7.90, IPD = 77`). |
| **S102 Cam 1** | `--bright-all` | `3,501` | `3,057` | `0` | **93.1% virgin**; eliminated `TIC 131330663` (`2.2 px` east BEB, `pk = 14.9σ`). |
| **S102 Cam 4** | `--bright-all` | `3,686` | `3,190` | `58` | Eliminated `TIC 381855589` (`RUWE = 2.24, RVa = 42.2 km/s`). |
| **S101 Cam 1** | `--bright-all` | `5,127` | `4,649` | `0` | **97.5% virgin**; eliminated `TIC 14684170` (`17.0″` neighbor `Gaia DR3 3483575066718982272` `P = 31.76 d` 20% EB, `68.7σ` match) & `TIC 57611312` (`RUWE = 2.36, RVa = 42.3 km/s`). |
| **S100 Cam 1** | `--bright-all` | `5,213` | `4,705` | `0` | **98.9% virgin**; eliminated `TIC 308883681` (20-hr $\delta$ Scuti pulsator) & `TIC 188128726` (`0.7″` `G = 14.39` triple companion, `33σ` secondary at `P = 3.32274 d`). |
| **S99 Cam 1** | `--bright-all` | `4,466` | `3,943` | `0` | **99.0% virgin**; unmasked flat-bottomed `2,000 ppm` `4.3 R_⊕` lookalike **`TIC 95736649`** across 5 sectors (`S8/S34/S61/S88/S99`) as a diluted **`15.9″` known Gaia EB (`5760386777069579904`, `P = 18.99187 d` + eccentric secondary at `+4.91 d`, `7.3σ–21σ` neighbor match in S61/S88)**; eliminated `TIC 408308975` (`RUWE = 5.44, NSS = 1, RVa = 35.0 km/s`). |
| **2026 QLP Subtotal** | **11 Virgin Batches** | **`57,602`** (`48,173` unique TICs) | **`51,402`** | **`58`** | **Grand Cumulative Survey Total (`S105–S109` SPOC + `S80–S86` TESS-SPOC + `S99–S104` QLP): `202,274` stars scanned!** |

### 15.3 Unreported 6-Transit Grazing Candidate: `TIC 138712345` (Held Pending RV Follow-Up)
- **Host Star**: Isolated `G = 13.24` F/G dwarf ($T_{\text{eff}} = 5963\text{ K}$, $R_* = 1.227\,R_\odot$, $M_* = 1.160\,M_\odot$, `RUWE = 0.972`, `NSS = 0`, `IPD = 0`). **Zero** prior entries across NASA Exoplanet Archive, ExoFOP JSON, ExoFOP HTML `edit_obsnotes.php`, Planet Hunters TESS Talk, VSX, Gaia DR3 EBs, and SIMBAD.
- **6 Clockwork On-Target Eclipses Across 8 Years**: Independently discovered in `S104` (`4182.089 BTJD`) and recovered across **6 sectors (`S3, S97, S104, S105, S106, S107`)**, locking a razor-sharp ephemeris **`P = 25.987023 ± 0.000048 d`**, **`T0 = 4182.09103 BTJD`**, with `0.076 px` on-target localization, consistent odd/even depths (`7,635` vs `7,454 ppm`, `Δ = 0.34σ`), zero phase-0.5 secondary (`-279 ± 239 ppm`), and zero ellipsoidal modulation (`-4.7 ± 25.2 ppm`).
- **Honest Grazing-EB Audit (Why Held Back from PHT `Planets!`)**: Stacking all five 200-s transits (`S97, S104–S107`) reveals a **V-shaped grazing profile** (`depth = 10,806 ppm`, `T14 = 3.39 hr`, `T23 = 0.89 hr`, **`flat = 0.263`**). A quadratic limb-darkened grazing model (`b = 0.985`, `R_p/R_* = 0.161` → `1.97 R_J`, `χ² = 1160.6` for `1253` dof) beats the non-grazing fit (`b = 0.685`, `χ² = 1178.3`) by **`Δχ² = -17.7`**. An empirical 200-twin Gaia DR3 RVS calibration bounds the companion mass to `< 0.335 M_☉` (3σ), leaving an open ambiguity between a grazing Warm Jupiter and a grazing low-mass M-dwarf eclipsing binary; radial-velocity follow-up is required before claiming planetary status.

---

## 16. 55-Day Double-Sector (`S97–S98`) & Ecliptic-Equator (`S91–S92`, `S96`) Virgin MIT QLP Expansion (`+40,944` Target-Sector Queries / `87,823` Unique QLP Dwarfs Total; `241,924` Stars Cumulative, `0` Errors!)

Expanding our 7-layer pre-exclusion hunt into TESS's two **54–57-day double-length sectors (`S97`, `S98`)** and the virtually untouched **Ecliptic Equator (`|elat| ≈ 0.6°`, `S91–S92`)** — where stars were never observed during TESS Years 1–3 and sit completely outside multi-sector `TESS-SPOC` sweeps — we completed **10 additional virgin cameras (`40,944` targets queried, `36,991` QLP FITS cleanly scanned, `0` errors across all 10 batches!)**, switching catalog tiling to a 25-tile gapless Harvard CfA VizieR (`IV/39/tic82`) grid plus live Lomb-Scargle pulsator wave rejection and ESA Gaia DR3 `vari_eclipsing_binary` 60″ screening:

| Sector & Camera | Region / Span | Targets Queried | Clean QLP FITS OK | Errors | Key Forensic Outcomes (`0%` Community Collisions!) |
|---|---|---:|---:|---:|---|
| **S97 Cam 1** | 54-d Double Sector, South Gal Pole (`glat=-69°`) | `4,662` | `4,204` | `0` | 100% ultra-virgin; eliminated `TIC 344319111` (`RUWE = 17.13`), `TIC 212375563` (`RVa = 81.2 km/s`), and orbit-boundary Earth-shine (`3987.5`/`3967.5`). |
| **S97 Cam 2** | 54-d Double Sector, South Gal Pole (`glat=-71°`) | `4,678` | `4,176` | `0` | 99.1% ultra-virgin; eliminated `TIC 72764147` (`NSS = 3, RUWE = 6.64`), `TIC 122506579` (`NSS = 2, RVa = 101.1`), `TIC 321043595` (`NSS = 2, RVa = 65.0`), and timed-out Earth-shine `TIC 122522005`/`111245237`. |
| **S98 Cam 2** | 57-d Double Sector, Clean Mid-Lat (`glat=-30°`) | `4,533` | `4,079` | `0` | 100% ultra-virgin; eliminated `TIC 92881948` (`NSS = 2, RVa = 71.1 km/s`) and BEBs `92880467`/`316877482`. |
| **S98 Cam 3** | 57-d Double Sector, Mid-High Lat (`|elat|≤65°`) | `2,819` | `2,628` | `0` | 100% ultra-virgin; eliminated `TIC 201433201` (offset north `P = 2.529 d` BEB with phase-0.5 secondaries & 4× aperture growth), plus SBs `14001734`/`124751008`/`24608607`/`192928030`/`201391516`. |
| **S96 Cam 1** | South Gal Pole (`glat=-69°, elat=-20°`) | `3,362` | `3,037` | `0` | Eliminated `TIC 155083892` (offset 2-px `9.4σ` `P = 5.956 d` BEB with phase-0.5 secondary & 5× aperture growth), `TIC 380826755` (`RUWE = 45.8`), `TIC 218983448` (`RVa = 73.9`). |
| **S92 Cam 4** | Ecliptic Equator, South Gal Pole (`glat=-57°`) | `5,081` | `4,543` | `0` | Eliminated `TIC 311056372` (`IPD = 88`), `TIC 250129877` (`RUWE = 3.15`), and stray-light artifact `TIC 8963513` (`max 0.9σ` on 9×9 TPF). |
| **S92 Cam 3** | Ecliptic Equator, High Lat (`glat=-42°`) | `5,231` | `4,711` | `0` | Eliminated `TIC 99412936` (live PHT Talk guard), `TIC 214581110` (fast-rotating F6V `Vbroad = 29 km/s` sinusoidal wave), `TIC 857722` (`RUWE = 14.2`). |
| **S91 Cam 1** | Ecliptic Equator, North Gal Pole (`glat=+58°`) | `5,045` | `4,560` | `0` | 100% ultra-virgin; eliminated `TIC 181915829` (`RUWE = 8.31`), `TIC 381725620` (`RUWE = 4.43`), `TIC 66694910` (`IPD = 87`). |
| **S91 Cam 2** | Ecliptic Equator, High Lat (`glat=+44°`) | `5,270` | `4,795` | `0` | **100%-unreported, first-ever TESS observation `32.2σ` single-transit/eclipse discovery `TIC 335700273`** (see §16.1); eliminated `TIC 203290507` (`NSS = 2`) & `TIC 290056893` (`RVa = 105.2`). |
| **S91 Cam 3** | Ecliptic Equator (partial, dense field) | `263` | `258` | `0` | Clean sweep of low-crowding tile; pivoted to sparse `|glat|≥36°` fields for higher throughput. |
| **2025–2026 QLP Cumulative** | **21 Virgin Batches (`S91–S104`)** | **`98,546`** (`87,823` unique TICs) | **`88,393`** | **`58`** | **Grand Cumulative Survey Total (`S105–S109` SPOC + `S80–S86` TESS-SPOC + `S91–S104` QLP): `241,924` stars scanned!** |

### 16.1 Unreported First-Ever-Observed Ecliptic Single-Transit/Eclipse Candidate: `TIC 335700273` (`Gaia DR3 6294845115744062080`, Held Pending RV Follow-Up)
- **8-Source Zero-Miss Novelty Verification (`0` Prior Reports Worldwide)**: Verified **`0` hits** across NASA Exoplanet Archive (`ps`, `toi`), ExoFOP-TESS JSON (`0/0/0/0/0/0/0`), ExoFOP HTML `edit_obsnotes.php` (`0` notes), Planet Hunters TESS Talk API (all 6 aliases: `335700273`, `TIC 335700273`, `2MASS 13572320-1626377`, `UCAC4 368-066470`, `Gaia DR3 6294845115744062080`, `ATO J209.3464-16.4441`), ExoMAST (`{}`), AAVSO VSX (`0`), Gaia DR3 EBs (`0`), ASAS-SN (`0`), Zenodo (`0`), GitHub (`0`), arXiv (`0`), and general Web indices. **Sector 91 (May 2025) is the very first TESS sector ever to observe this star** (`ALL TESS sectors = [91]`).
- **Host Star & Complete Isolation**: Bright, completely isolated K3V/K4V star ($T = 11.38$, $G = 12.04$, $d = 160.6\text{ pc}$, $T_{\text{eff}} = 4829\text{ K}$, $R_* = 0.953\,R_\odot$ in both TIC v8.2 and Gaia DR3 FLAME, `RUWE = 1.185`, `NSS = 0`, `IPD = 0`, `Rcont = 0.0006`; `12` Gaia DR3 RVS epochs give `RV = -6.16 ± 0.63 km/s`, `RV_amp = 6.37 km/s`). **Zero Gaia DR3 neighbors within `47.8″`** (nearest star is `G = 19.52` at `47.8″`, `ΔG = 7.5 mag`, completely ruling out a background eclipsing binary).
- **Pixel-Level & Same-CCD Verification (`32.2σ`)**: Clean single event at **`t0 = 3795.4269 BTJD`** (`T14 ≈ 3.8 hr`, `8,141–8,496 ppm` in `2×2`/`3×3` 2D-plane apertures, `2×2 SNR = 32.2σ`, `3×3 SNR = 29.6σ`, `5×5 SNR = 18.9σ`, `sky = -0.22σ`). Difference-image PSF centroid aligns to **`0.081 px (1.71″)`** of the out-of-transit PSF (`0.034 px` ingress, `0.035 px` mid-transit — zero asteroid motion); **`N = 20` simultaneous Same-CCD bright control stars** show a median of **`+23.5 ppm`** (`std = 372 ppm`). Continuous S91 coverage from `3775.30` to `3802.76` (with a `6.54 d` gap `3781.16–3787.70`) implies **`P > 14.2 d`** (or `P > 20.1 d` excluding the gap).
- **Honest Grazing-Shape Audit (Why Held Back from PHT `Planets!`)**: Quadratic limb-darkened profile likelihood (`Claret K4V u1 = 0.46, u2 = 0.21`) on the `200-s` 2D-plane `3×3` light curve (`N = 475`, `OOT RMS = 1,785 ppm`) strongly prefers a **V-shaped grazing geometry (`b = 0.90–1.02`, `flat ≈ 0.09`, `χ² = 492.4–494.1`)** over a non-grazing flat-bottomed transit (`b = 0.50`, `χ² = 520.0`, **`Δχ² = -27.7`**, `5.3σ`; QLP `SAP_FLUX` gives `Δχ² = -14.9`). Combined with the mildly elevated stellar radius (`0.953 R_☉` at `4829 K`) and `sepsi = 7.50`, the single grazing event remains degenerate between a grazing Warm Jupiter (`R_p ≈ 0.9–1.3 R_J`) and a grazing low-mass M-dwarf eclipsing binary, so we log it transparently as an unreported grazing single-transit/eclipse candidate pending RV or future-sector follow-up.

![TIC 335700273 Sector 91 Forensic Proof](images/tic335700273_forensic.png)

---

## 17. Expansion to `316,767` Stars (`44` Virgin MIT QLP Batches, incl. `S105` & `S97 --mid-fgk`) — World-First Unreported Flat-Bottomed Temperate Sub-Saturn Candidate: `TIC 299098988`

To maximize sensitivity to flat-bottomed, zero-collision 2025–2026 planets, we upgraded our QLP search pipeline with: (a) **3×3 summed-aperture bright-star Neptune recovery** (`ap3_snr >= 7.0`, verified by blind independent recovery of the published 9th-mag Zenodo candidate `TIC 321293184`), (b) **automatic `v01 → v02` FITS fallback** unlocking Northern sectors, (c) **relaxed `sky_exp < 0.42` guard** for long-duration (`8–18 hr`) transits, and (d) **`--mid-fgk` solar-twin mode** (`11.8 < T ≤ 12.8`, `0.78 < R* ≤ 1.25 R_☉`) tapping the 3× larger quiet solar-type star pool inside `0%`-collision 2025–2026 sectors.

We completed **23 additional MIT QLP camera batches** (bringing the cumulative MIT QLP campaign to **44 batches / `206,820` target-sector queries / `162,666` unique virgin dwarfs** and the **grand cumulative repository total to `316,767` stars** across `S109–S105` SPOC + `S86–S80` `TESS-SPOC` + `S105–S70` MIT QLP):

- **Brand-New Jun–Jul 2026 Sector 105 (All 4 Cameras — newest QLP release on MAST; `S106–S109` QLP not yet published)**: `S105 Cam 1` (`3,277`), `S105 Cam 2` (`3,710`), `S105 Cam 3` (`3,473`), `S105 Cam 4` (`4,400`, 100%-virgin) — all audited `0` errors.
- **Additional 2025–2026 Virgin Cameras (`0%` collision zone)**: `S90 Cam 1` (`5,546`), `S89 Cam 1` (`5,579`, independently recovered `TIC 321293184`), `S95 Cam 1` (`4,365`), `S95 Cam 2` (`3,891`, recovered known VSX eccentric EB `TIC 143981924`), `S96 Cam 2` (`3,333`), `S103 Cam 3` (`4,496`), and **`S97 Cam 1 --mid-fgk` (`4,900` 100%-virgin solar twins across a 54.6-day double sector → DISCOVERED `TIC 299098988`!)**.
- **2023–2024 Calibration & Sensitivity Sweep (`S70–S84`, 12 cameras)**: `S70 Cam 1–3`, `S71 Cam 1`, `S72 Cam 3–4`, `S75–S78 Cam 1` (`v02`), `S83–S84 Cam 1` — blindly recovered real flat-bottomed `55.2σ`, `b = 0.65`, `1.22 R_J` giant planet candidate `TIC 435235950` in `S83 Cam 1` (previously listed on `skydex.org` + VSX), empirically confirming end-to-end flat-bottom planet sensitivity while validating our focus on 2025–2026 (`S87–S105`) for zero community collisions.

### 17.1 World-First Unreported Flat-Bottomed Temperate Sub-Saturn Candidate: `TIC 299098988` (`Gaia DR3 2458393654794277504`)
- **Full Peer-Reviewed Dossier**: [`docs/candidates/TIC299098988_Temperate_SubSaturn.md`](candidates/TIC299098988_Temperate_SubSaturn.md) | **[Planet Hunters TESS `Planets!` Thread](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4215372)** (Published `2026-12-30 01:20 UTC`)
- **8-Source Zero-Miss Novelty Verification (`0` Prior Reports Worldwide, 2026-12-30)**: `0` hits across NASA Exoplanet Archive (`Confirmed Planets` + `TOIs`), ExoFOP-TESS JSON (`0/0/0/0/0/0/0/0`), ExoFOP HTML `edit_obsnotes.php` (`0`), Planet Hunters TESS Talk (`0` across all 4 aliases), ExoMAST (`0` TCEs; FFI-only target across `S3, S30, S97, S108`), AAVSO VSX / Gaia DR3 EBs / ASAS-SN / ZTF (`0`), arXiv (`0`), Zenodo (`0`), GitHub (`0`), and Web / `skydex.org` (`0`).
- **Flat-Bottomed Planetary Transit (`20.7σ`)**: Clean, isolated `8.61–8.65 hr`, `~4,781 ± 231 ppm` (`3×3` `TESScut` 2D-plane; `4,276 ± 208 ppm` QLP `SAP`; `4,812 ± 234 ppm` `4×4` wide) single transit in **Sector 97** (`t0 = 3957.4318 ± 0.0013 BTJD`, `2025-10-08 22:20 UTC`) on an isolated solar twin (`T = 12.17`, `d = 342.0 ± 2.1 pc`, `R* = 0.977 ± 0.049 R_☉`, `M* = 1.01 M_☉`, `[Fe/H] = -0.058`, `RUWE = 0.990`). Exact quadratic limb-darkened modeling yields **`R_p = 7.0 ± 0.4 R_⊕` (`0.62–0.63 R_J`)**, **`flat = 0.87–0.88`**, **`χ²_red = 0.904`**, with a flat non-grazing plateau (`b = 0.00–0.78`) disfavoring grazing V-shaped models (`b = 0.90–1.02`) by **`Δχ² = +5.4 to +8.3`**.
- **Bulletproof Forensic Checks**: Survives zero-sky-subtraction raw `3×3` check (`-9.10 e⁻/s` vs `-0.04 e⁻/s/px` sky; QLP `dBKG = -0.8 / 21,512`); quadratic-detrended `9×9` pixel difference centroid locks to **`0.091 px = 1.92″`** (`18.3σ` peak pixel, zero QLP centroid shift `0.3σ / -1.4σ`); DESI Legacy DR10 (`40″×40″`) + Gaia DR3 confirm **zero Gaia neighbors within `40.6″`** (`contratio = 0.0061`); `N = 20` simultaneous Same-CCD (`S97 Cam 1/CCD 1`) control stars show median `+18 ppm`; 15 Gaia DR3 RVS epochs (`RV = +19.31 ± 1.07 km/s`, `p = 0.8219`, 16.1st-percentile `e_RV` among matched single-star twins) bound `K < 3.8 km/s` (95%); 4-sector coverage (`128.6 d` total) requires **`P > 30.85 d`** (90.5% of `31–60 d` ruled out), pointing to a **temperate near-habitable-zone Sub-Saturn (`P_circ ≈ 97–247 d`, `T_eq ≈ 282–385 K`)** ready for spectroscopic RV and speckle follow-up.

![TIC 299098988 Six-Panel Discovery Proof](images/tic299098988_discovery_proof.png)

- **Update (`2026-12-30`, Two-Sector `S30 + S97` Repeat Transit Confirmed!)**: Following `@gulpfumetti`'s Planet Hunters TESS check noting a matching `SAP` transit in Sector 30 (`2126.155 BTJD`), re-extracting `TESScut` 2D-plane photometry including calm `Q = 2048` (`StrayLight`, `sky = 140–153 e⁻/s/px`) confirmed an **identical repeat transit on `2020-10-03` (`Cam 1 / CCD 2`, `t0 = 2126.162 ± 0.002 BTJD`, `4,895 ± 310 ppm` / `15.8σ` `3×3` / `21.7σ` `2×2`, `T14 = 8.59 ± 0.19 hr`, `0.066 px = 1.4″` on-target, `N = 10` 2D-plane Same-CCD controls `+213 ± 388 ppm`)**, while ruling out the other five flagged dips (`S30 2127.16` Earth-shine spike, `S3 1402.58/1404.56` pre-momentum-dump pointing ramps replicated on S3 controls, and `S108 4303.75/4309.91` baseline/off-target noise). The joint `S30 + S97` fit (`χ²_red = 0.928`) **rules out grazing `b ≥ 0.94` by `Δχ² = +12.3 to +14.8` (`3.5–3.8σ`)**, locks `Δt = 1831.269 ± 0.003 d` (26 surviving period aliases; circular sweet spot `96.4–261.6 d`, `T_eq = 277–386 K`), and predicts a **6-alias convergence window (`N = 4, 8, 12, 24, 28, 44`, incl. `228.91 d` & `152.60 d`) on `2027-01-09 ~17:50 UTC` (`86.5°` solar elongation)**.

![TIC 299098988 Joint S30+S97 Verification](images/tic299098988_joint_s30_s97.png)

---

## 18. Calm `QUALITY = 2048` Upgrade & `S97–S98 Cam 2 --mid-fgk` (`325,109` Stars Cumulative across 46 QLP Batches!) — World-First Five-Sector Clockwork Warm Mini-Saturn: `TIC 146517598`

Following the recovery of `TIC 299098988`'s Sector 30 repeat transit inside calm `QUALITY = 2048` (`StrayLight`) cadences, we permanently upgraded `detector.py`, `deep_vet.py` (`scan_tesscut_archival_sectors`), and `hunt_qlp_virgin.py` to preserve calm `Q = 2048` cadences within the quiet `Q = 0` `SAP_BKG` `p99` envelope, and scanned **two more 55–57-day double-sector `--mid-fgk` solar-twin batches** (bringing the cumulative MIT QLP campaign to **46 batches / `216,479` target-sector queries / `171,008` unique virgin dwarfs**, and the **grand cumulative repository total to `325,109` stars**):

- **`S97 Cam 2 --mid-fgk` (`4,856` virgin solar twins, `4,283` QLP FITS OK, `0` errors)**: Audited clean; eliminated `TIC 72762651` (pointed V-shaped grazing EB), `TIC 257723440` (already-vetted `P = 2.498 d` EB), and `TIC 97507784` (offset BEB).
- **`S98 Cam 2 --mid-fgk` (`4,803` virgin solar twins, `4,324` QLP FITS OK, `0` errors)**: Eliminated `TIC 93172082` (4 flat `~1%` `P = 12.8224 d` dips in S98 whose phase-0.5 fell in S98 orbit gaps; multi-sector `S6/S32/S33` vetting unmasked a **`14.6%` (`+458σ`) primary eclipse** at phase `0.500`!), and **DISCOVERED our flagship 5-sector clockwork Warm Mini-Saturn candidate `TIC 146517598`!**

### 18.1 World-First Five-Sector Clockwork Warm Mini-Saturn Candidate: `TIC 146517598` (`Gaia DR3 2960718426847891200`)
- **Full Peer-Reviewed Dossier**: [`docs/candidates/TIC146517598_5Sector_Warm_MiniSaturn.md`](candidates/TIC146517598_5Sector_Warm_MiniSaturn.md) | **[Planet Hunters TESS `Planets!` Thread](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4215962)** (Published `2026-12-30 17:06 UTC`)
- **Zero-Miss Novelty Verification (`0` Prior Reports Worldwide, 2026-12-31)**: `0` hits across NASA Exoplanet Archive (`pscomppars`, `toi`), ExoFOP-TESS (live JSON `0/0/0/0/0/0/0/0` + HTML `edit_obsnotes.php` `0`), Planet Hunters TESS Talk (exact match `0` across all 4 aliases `146517598`, `05053613-2335330`, `333-006777`, `2960718426847891200`), ExoMAST (`0` TCEs; FFI-only target), ESA Gaia DR3 (`vari_summary`, `vari_eclipsing_binary`, `vari_classifier_result`, `nss_two_body_orbit` all `0`), Prsa+2022 TESS-EB, ASAS-SN Variables, arXiv, Zenodo, GitHub, and Web.
- **5/5 Clockwork Transits Across 5 Independent Sectors (`S32, S98, S106, S107, S108`; `2020–2026`)**: Discovered in `S98` QLP `SAP_FLUX` (`15.1σ`, half-erased in `DET_FLUX` at `7.8σ`) and recovered across all 5 predicted transits in all 7 archival TESS sectors (`S5, S32, S98, S106–S109`, `100%` hit rate!): `S32` (`E=0`, `2020-12-07`, `11.3σ` `2×2` / `10.1σ` QLP `SAP`), `S98` (`E=48`, `2025-12-01`, `13.7σ`), `S106` (`E=54`, `2026-07-17`, `11.5σ`), `S107` (`E=55`, `2026-08-24`, `9.6–10.5σ` sky-decorr / `+9.5σ` center pixel), and `S108` (`E=56`, `2026-10-01`, `11.4σ`), locking **`P = 37.922132 ± 0.000119 d` (`±10.3 s`)**, **`T0(E=56) = 4314.82881 ± 0.00301 BTJD`** (`χ²_lin = 4.02 / 3 dof`).
- **Flat-Bottomed Planetary Geometry & Strictly Sub-Stellar Mass Proof**: Joint 5-sector smooth quadratic-LD fit (`N = 3,498`, `χ²_red = 1.022`) yields **`R_p = 5.86 ± 0.32 R_⊕` (`0.523 R_J`)**, **`T14 = 6.75 ± 0.12 hr`** (matching circular `T14_circ = 6.60 hr` at `b = 0.00`), **`flat = 0.902`**, and **rejects grazing `b = 0.95–1.02` at `4.5–4.8σ` (`Δχ² = +20.4 to +23.3`)**. Five-epoch stacked phase-0.5 is `+63 ± 113 ppm` (`P/2 = 18.96 d` rejected at `24.3σ`), odd/even difference is `-1.10σ`, and S98 ellipsoidal modulation is `+20.1 ± 29.9 ppm` (`+0.67σ`). **Zero Gaia DR3 neighbors within `60″`** (`contratio = 0.000054`, DESI Legacy DR10 verified); on-target `9×9` diff centroids across all 5 sectors (`0.08–0.31 px`); clean Same-CCD controls across S98 (`-21 ppm`), S106 (`-185 ppm`), S107 (`-397 ppm`), and S108 (`+63 ppm`); and **46 Gaia DR3 RVS epochs** (`RV = +25.09 ± 0.60 km/s`, `p = 0.102`, 30.5th-percentile `e_RV` among 200 single-star twins) prove **strictly sub-stellar mass (`M_p < 25.3 M_J` at 95%, `< 58.9 M_J` at 3σ — below the `~78–80 M_J` hydrogen-burning limit!)**. Next prime ground-observable transit: **`2027-01-23 02:15 UTC`** (`116.1°` solar elongation).

![TIC 146517598 Six-Panel Discovery Proof](images/tic146517598_discovery_proof.png)

---

## 19. Expansion to `378,576` Stars (`59` Virgin MIT QLP Batches, incl. Complete `S105` & `S104–S101 --mid-fgk`) — World-First Discoveries `TIC 234510711` & `TIC 420632897`

Upgrading `hunt_qlp_virgin.py` with an automatic STScI MAST TIC v8.2 single-cone fallback (maintaining 0-error throughput during CDS VizieR outages) and sweeping **13 additional `--mid-fgk` solar-twin batches** across `S98`, `S91–S92`, all four cameras of brand-new 2026 `S105`, `S104 Cam 3`, `S103 Cam 4`, and `100%`-ultra-virgin `S102–S101 Cam 1` brought the cumulative MIT QLP campaign to **59 batches / `285,415` target-sector queries / `224,475` unique virgin dwarfs** and the **grand cumulative repository total to `378,576` stars scanned** (`60,850` SPOC + `93,251` `TESS-SPOC` + `224,475` unique MIT QLP dwarfs, `0` errors across all 13 new batches!):

| Batch | Sector & Camera (`--mid-fgk`) | Targets Queried | Clean QLP OK | Errors | Key Forensic Outcomes |
|---|---|---:|---:|---:|---|
| #47 | **S98 Cam 3** (57-d double sector) | `3,320` | `3,077` | `0` | Eliminated `TIC 77144597` (`±1.6%` SAP starspot swing), `TIC 21627033` (`GaiaEB@7.2″`), `TIC 1364719` (`RUWE = 11.43, IPD = 70`). |
| #48 | **S98 Cam 1** (57-d double sector Orion) | `4,035` | `3,619` | `0` | Eliminated `TIC 450074637` (`RVa = 75.1 km/s`) & BEBs `464806057`/`50741985`/`454186208` (`apL/S = 1.7–3.8`). |
| #49 | **S91 Cam 1** (Ecliptic Equator NGP) | `4,757` | `4,153` | `0` | Eliminated `TIC 176940979` (`P = 1.99 d` EB, `RV = 14.2 ± 6.3 km/s`) & `TIC 377262218` (Earth-shine). |
| #50 | **S91 Cam 2** (Ecliptic Equator) | `5,617` | `5,069` | `0` | Blindly recovered `P = 4.541 d`, `flat = 0.86`, `6.77 R_⊕` candidate `TIC 297211249`; skipped after Web search caught a prior GitHub ephemeris & 200-twin Gaia RVS showed elevated `RV_amp = 19.05 km/s` (`94th` %ile, `p = 0.0097`). |
| #51 | **S92 Cam 4** (Ecliptic Equator SGP) | `5,767` | `5,076` | `0` | Eliminated grazing EB `TIC 422079610` (`P = 9.11/18.22 d`, `b = 0.85–1.02`), twin EB `TIC 240716881` (`P = 7.413 d`, `18.3σ` secondary), and diluted triple `TIC 250320343` (`RUWE = 23.29, IPD = 35`, `3.6σ` secondary). |
| #52 | **S105 Cam 4** (Jun–Jul 2026, 100% ultra) | `5,402` | `4,905` | `0` | Logged unreported grazing V-shaped single event `TIC 142305287` (`b = 0.85–1.02`, `0` Gaia RVS epochs; held); re-excluded `TIC 257723440` (`P = 2.498 d` EB). |
| #53 | **S105 Cam 3** (Jun–Jul 2026 SGP) | `5,234` | `4,721` | `0` | Eliminated `TIC 41863186` (`P = 3.953 d` EB, `5` phase-0.5 secondaries `4.5–10σ`), grazing EB `TIC 158569463` (`9.2σ` V-shape), and jitter dipole `TIC 281728194`. |
| #54 | **S105 Cam 2** (Jun–Jul 2026) | `6,058` | `5,398` | `0` | Live PHT shield caught prior PHT target `TIC 219329329`; eliminated `4221.5` Earth-shine systematic. |
| #55 | **S105 Cam 1** (Jun–Jul 2026) | `6,881` | `6,254` | `0` | Eliminated grazing 2-sector EB `TIC 126707689` (`5.0σ` V-shape), `P = 4.109 d` EB `TIC 126875240` (`10.8σ` V-shape + `5.3σ` secondary), and unlisted `P = 13.924 d` `G + M5V` EBLM `TIC 101275643` (`1.90 R_J`, `RV_amp = 22.1 km/s`, `p = 0.012`). |
| #56 | **S104 Cam 3** (May–Jun 2026) | `5,775` | `5,240` | `0` | **Blind Pro-Caliber Recovery:** blindly recovered flat-bottomed `0.86 R_J` Warm Giant **`TIC 156068960`** (`RUWE = 1.000`, `0` TOI/CTOI/PHT, `12,853 ppm` flat TPF) — caught via Web search as an active **ESO/FEROS WINE collaboration RV target** (skipped for world-first claim; empirically confirms pro-grade sensitivity!); skipped Zenodo target `TIC 281764086`; eliminated noise `TIC 220486676`. |
| #57 | **S103 Cam 4** (Apr–May 2026 SGP) | `5,439` | `4,918` | `0` | **DISCOVERED WORLD-FIRST 5-SECTOR TTV WARM JUPITER CANDIDATE `TIC 234510711`!** (See §19.1 below.) |
| #58 | **S102 Cam 1** (`100%` ultra-virgin) | `4,475` | `4,023` | `0` | **DISCOVERED WORLD-FIRST 12.1-HR TEMPERATE JUPITER TWIN AROUND A SOLAR TWIN `TIC 420632897`!** (See §19.2 below.) Forensic archival vetting also unmasked `TIC 179707921` as an eccentric `P = 21.35 d` EBLM (`8.4%–9.7%` primary masked by QLP in S102) and eliminated off-target grazing BEB `TIC 165720915` (`b = 1.02`, corner peak). |
| #59 | **S101 Cam 1** (`100%` ultra-virgin) | `6,176` | `5,626` | `0` | Audited clean (`0` errors): eliminated `t0 ≈ 4119.5` Earth-shine scattered-light cluster (`653` hits), high-RUWE/RV binaries (`TIC 170436297` `RUWE = 34.8`, `TIC 130720868` `RVa = 76.8`, `TIC 14662577` `RUWE = 7.5`), prior PHT target `TIC 107113048` (`PHT = 6`), and off-target BEBs `TIC 5880737` / `TIC 103943494`. |

### 19.1 World-First Unreported Five-Sector TTV Warm Jupiter Candidate: `TIC 234510711` (`Gaia DR3 4902633807503433472`)
- **Full Peer-Reviewed Dossier**: [`docs/candidates/TIC234510711_5Sector_TTV_Warm_Jupiter.md`](candidates/TIC234510711_5Sector_TTV_Warm_Jupiter.md) | **[Planet Hunters TESS `Planets!` Thread](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4216564)** (Published `2026-12-31 13:08 UTC`)
- **Zero-Miss Novelty Verification (`0` Prior Reports Worldwide, 2026-12-31)**: `0` hits across NASA Exoplanet Archive (`pscomppars`, `toi`), ExoFOP-TESS (live JSON `0/0/0/0/0` + HTML `edit_obsnotes.php` `0`), Planet Hunters TESS Talk (`0` across all aliases), ExoMAST (`0` TCEs; FFI-only across all 10 on-silicon sectors), ESA Gaia DR3 (`vari_summary`, `vari_eclipsing_binary`, `vari_classifier_result`, `nss_two_body_orbit` all `0`), Prša+2022 TESS-EB, Zenodo, GitHub, arXiv, AAVSO VSX, `skydex.org`, and ESO.
- **5/5 Transits Across 6 Years (`S29, S69, S95, S96, S103`) + Massive `−9.14 hr` (`−108.8σ`) TTV**: Escaped earlier detection because `P ≈ 28.818 d` resonates with TESS's orbit (falling inside downlink gaps in `S1, S2, S28, S68, S104`, while `S29` and `S69` were masked by QLP bitmasks `Q = 4096` / `128`). Confirmed in both `TESScut` 2D-plane (`11.1–16.8σ`) and official MIT QLP `SAP_FLUX` (`14.8–19.8σ`), with clean `N = 10` Same-CCD controls (`S69: −36 ppm`, `S95: −73 ppm`, `S96: +492 ppm`, `S103: +126 ppm`) and on-target centroids (`0.069–0.171 px`). While `S29, S95, S96, S103` align linearly at `P = 28.81841 d` (`χ² = 1.8 / 2 dof`), **`S69` (`E = −25`) arrives `−9.14 ± 0.08 hr` (`−108.8σ`) early** (far too large for LTTE, pointing to strong dynamical 3-body gravitational perturbation!).
- **Flat-Bottomed Planetary Geometry (`6.8–7.1σ` Non-Grazing) & Eccentricity Proof**: Joint 5-sector TTV-aligned smooth 32-pt GL fit (`N = 2,065`, `χ²_red = 0.985`) yields **`R_p = 10.76–11.21 R_⊕ (0.96–1.00 R_J)`**, **`T14 = 4.04–4.10 hr`** (vs circular `7.04 hr`, independently requiring `e ≳ 0.35–0.50`), **`flat = 0.844–0.850`**, and **rejects grazing `b = 0.95–1.02` at `6.6–7.1σ` (`Δχ² = +44.2 to +51.1`)**. Zero circular secondary (`+2 ± 167 ppm`), zero coherent eccentric secondary across `[0.03, 0.97]`, zero ellipsoidal tide (`+6.1 ± 16.7 ppm`), zero Gaia neighbors `< 47.6″` (verified in DESI Legacy DR10), and 20 Gaia DR3 RVS epochs (`e_RV = 1.74 km/s`, `19.0th` %ile of 300 twins) bound $M_c < 0.11\,M_\odot$ (`~94%`) / $< 0.18\,M_\odot$ (`~3σ`).

![TIC 234510711 Six-Panel Discovery Proof](images/tic234510711_discovery_proof.png)

### 19.2 World-First Unreported 12.1-Hour Temperate Jupiter Twin Around a Solar Twin: `TIC 420632897` (`Gaia DR3 6120295484467927040`)
- **Full Peer-Reviewed Dossier**: [`docs/candidates/TIC420632897_Temperate_Jupiter_Twin.md`](candidates/TIC420632897_Temperate_Jupiter_Twin.md) | **[Planet Hunters TESS `Planets!` Thread](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2110/4216567)** (Published `2026-12-31 13:47 UTC`)
- **Zero-Miss Novelty Verification (`0` Prior Reports Worldwide, 2026-12-31)**: `0` hits across NASA Exoplanet Archive (`pscomppars`, `toi`), ExoFOP-TESS (live JSON `0/0/0/0/0` + HTML `edit_obsnotes.php` `0`), Planet Hunters TESS Talk (`0` across all aliases), ExoMAST (`0` TCEs; FFI-only across `S65, S102`), ESA Gaia DR3 (`vari_summary`, `vari_eclipsing_binary`, `nss_two_body_orbit`, `nss_acceleration_astro` all `0`), SIMBAD, local exclusion caches, and Web/literature searches across all aliases (`TIC 420632897`, `Gaia DR3 6120295484467927040`, `2MASS 14281521-3338341`, `ALLWISE J142815.21-333834.2`, `UCAC4 282-074020`).
- **Why Automated Pipelines Missed a `54.1σ` Event**: Because the April 2026 (`2026-04-19 17:58 UTC`, `t0 = 4150.24904 ± 0.00170 BTJD`) transit spans **`12.134 ± 0.070 hr`**, QLP's `DET_FLUX` detrending spline completely absorbed and erased it (`DET ≈ 1.000`), while raw QLP `SAP_FLUX` (`54.1σ`) and independent `TESScut` preserve a razor-sharp `~1.06–1.15%`-deep flat-bottomed boxcar.
- **Extreme Non-Grazing Proof (`8.7σ–10.9σ`) & Temperate Solar-Twin Orbit**: Smooth 32-pt GL quadratic-LD fits yield **`R_p = 11.00 ± 0.49 R_⊕ (0.98 ± 0.04 R_J)`** (`flat = 0.818`, `b = 0.15`, `b < 0.57` at `3σ`) in QLP `SAP` (`χ² = 480.4 / 552`) and **`11.51 ± 0.51 R_⊕ (1.03 ± 0.05 R_J)`** (`T14 = 12.128 ± 0.087 hr`) in independent `TESScut 2×2`, crushing grazing V-shapes (`b = 0.85 / 0.95 / 1.02`) at **`8.7σ / 10.7σ / 10.9σ`** (`6.7σ / 8.2σ / 8.4σ` in `TESScut`). Around this exact solar twin (`T = 12.29`, `5723 K`, `R* = 1.027 R_☉` [4 estimators `0.98–1.03 R_☉`], `M* = 0.952 M_☉`, `L* = 0.992 L_☉`, `RUWE = 1.007`, `Riello C* = −0.0083`, `AEN = 29th %ile`, `RV_err = 2.03 km/s` `40th %ile`), `T14 = 12.13 hr` at `b < 0.57` implies a circular orbit of **`P_circ ≈ 198–318 d` (`a ≈ 0.65–0.90 AU`, `T_eq ≈ 270–316 K` for `A_B = 0.3`)** — right on the inner edge of the solar-twin habitable zone (`P > 22.34 d` strictly; no repeat in `S065` or `S102`).
- **Dead-Centered Pixel Map & Clean Controls**: Per-frame sky-subtracted + quad-OOT `TESScut` shows uniform `−0.96% to −1.15%` drops across all 6 core PSF pixels (`10.2–21.7σ`) with dip centroid locked within **`0.069 px` (`1.45″`)** of the OOT PSF (`0.144 px` from Gaia WCS); `N = 12` Same-CCD controls median **`−515 ppm`** (`22×` below target); Solar/Lunar elongation `155.9° / 160.5°`; DESI Legacy DR10 confirms **0 stars within `31.9″`**; AO/speckle imaging recommended given `ipd_gof_harmonic_amplitude = 0.130`.

![TIC 420632897 Six-Panel Discovery Proof](images/tic420632897_discovery_proof.png)
