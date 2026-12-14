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
