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
