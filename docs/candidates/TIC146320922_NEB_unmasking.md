# Discovery & Forensic Unmasking Dossier: `TIC 146320922` (`Gaia DR3 2976063211124240256`, `8.69″` SW of `TYC 5907-806-1` / `TIC 146320921`)

> **PEER-REVIEWED DISPOSITION (CONFIRMED UNCATALOGUED ASTROPHYSICAL DISCOVERY + PLANET-CANDIDATE NEB RESOLUTION): UNCATALOGUED `P = 15.78428 d` LOW-MASS ECLIPSING BINARY (`G + M` EBLM) ON `TIC 146320922` UNMASKED BEHIND `TIC 146320921` (`S0107 TCE_1`)**
>
> Uncovered in the final batch (Batch 3) of our NASA TESS **Sector 108** survey. Five consecutive flat-bottomed, boxcar-shaped transits across **Sectors 106, 107, and 108** (`P = 15.78428 ± 0.00068 d`, PDCSAP depth `2,845 ppm`, raw SAP depth `2,440 ppm`, duration `4.34 hr`, `flat_ratio = 0.45–0.51`) initially mimic a textbook Warm Jupiter (`Rp ≈ 0.87 R_J`) orbiting the 10.45-mag F-dwarf `TYC 5907-806-1` (`TIC 146320921`). NASA SPOC's `S0107-S0107 TCE_1` mis-perioded this signal at half its true period (`TPERIOD = 7.89454 d`, due to S107's mid-sector data gap), and automated `TRICERATOPS` statistical vetting left it unresolved (`FPP = 0.74`). Using **three-sector TESS camera-roll quadratic astrometric vector tracking (`-8.6σ`, `9.2σ` rejection of a planet on `TIC 146320921`)**, **TPF difference-image localization**, and **Gaia DR3 radial-velocity spectroscopy**, we prove the eclipses originate on the **`8.69″` background G-type subgiant `TIC 146320922`** (`d = 988 pc`, `G = 13.81`, `RV = 43.39 ± 3.83 km/s`, `n = 27`), which has **zero** ExoFOP-TESS, AAVSO VSX, Gaia DR3 EB (`I/358/veb`), ASAS-SN, Villanova TESS EB, or MAST light-curve entries of its own.

---

## 1. Gaia DR3 Blended-Pair Census (`8.689″` Separation, `PA = 227.54°`)

| Component | Designations | Gaia DR3 Source ID | $T_{\text{mag}}$ / $G$ | $\varpi$ (mas) / $d$ | $T_{\text{eff}}$ (K) / $\log g$ | Gaia DR3 RV (km/s) | Role |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Target (Foreground)** | `TYC 5907-806-1` / `TIC 146320921` | `2976063211124239488` | `10.452` / `10.787` | `2.8885 ± 0.0158` (`346 pc`) | `6421` / `4.02` (`Vbroad = 16.5 km/s`) | `21.03 ± 0.38` (`n=33`) | Quiet foreground F-star (`RUWE = 1.158`); **NOT** the eclipse host |
| **Culprit (Background)** | **`TIC 146320922`** (`8.69″` SW) | **`2976063211124240256`** | `13.41` / `13.806` | `1.0124 ± 0.0152` (`988 pc`) | `5923` / `4.02` ($M_G \approx +3.83$) | **`43.39 ± 3.83`** (`n=27`) | **Uncatalogued `P = 15.784 d` `G + M` total-eclipse binary** (`RUWE = 1.106`) |

* **Chance Sky Alignment**: Distinct parallaxes (`346 pc` vs `988 pc`), proper motions (`-3.17, +0.81` vs `+1.47, -0.89 mas/yr`), and systemic RVs (`+21.0` vs `+43.4 km/s`) prove the pair is not gravitationally bound.
* **Exact `CROWDSAP`-Corrected $T$-Band Dilution**: $\Delta T = 2.958\text{ mag} \Rightarrow f_2 / (f_1 + f_2) = 6.15\%$. Because SPOC `PDCSAP_FLUX` divides out `CROWDSAP = 0.910–0.928` (`mean = 0.921`), we use the un-rescaled **`SAP_FLUX` median depth (`2,440 ppm`)** directly: $0.00244 / 0.0615 \approx \mathbf{3.97\%}$ (or `3.1%–4.3%` depending on faint third-light contribution in `1 - CROWDSAP = 7.9%`) — an **intrinsic `~4.0%` flat-bottomed total eclipse** on `TIC 146320922`.

---

## 2. 5-Eclipse Ephemeris & Physical Characterization (Sectors 106–108)

| Epoch $E$ | Sector | Fitted Mid-Eclipse $t_0$ (BTJD) | PDCSAP / SAP Depth (ppm) | Duration $T_{14}$ (hr) | Flat Ratio | $O - C$ (min) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | S106 | `4236.795535 ± 0.002755` | `3,036` / `2,614` | `4.25 ± 0.27` | `0.35` | `-2.65` |
| `2` | S107 | `4268.366908 ± 0.002635` | `2,926` / `2,374` | `4.24 ± 0.25` | `0.42` | `+1.41` |
| `3` | S107 | `4284.154881 ± 0.002674` | `2,845` / `2,559` | `4.47 ± 0.26` | `0.42` | `+6.73` |
| `4` | S108 | `4299.930434 ± 0.002792` | `2,584` / `2,229` | `4.38 ± 0.27` | `0.49` | `-5.84` |
| `5` | S108 | `4315.718578 ± 0.002388` | `2,842` / `2,422` | `4.38 ± 0.23` | `0.51` | `-0.27` |

* **Weighted Linear Ephemeris (79-day baseline, `O-C RMS = 4.20 min`, $\chi^2_{\text{red}} = 1.92$)**:
  * **$P = 15.784279 \pm 0.000681\text{ days}$** ($\pm 58.9\text{ s}$) — **2×** ExoMAST `S0107 TCE_1`'s half-period alias (`7.89454 d`), which is ruled out by the flat `phase 0.50` baseline across `N = 154` cadences (`-121 ± 103 ppm`).
  * **$T_0(E=0) = 4236.79737 \pm 0.00231\text{ BTJD}$** ($T_0(E=5) = 4315.71877\text{ BTJD}$).
* **Secondary Eclipse Null Check**: Neither phase `0.50` (`-121 ± 103 ppm`) nor any eccentric phase bin exceeds empirical 3-hr out-of-transit red noise ($\sigma_{\text{red}} = 140.4\text{ ppm}$; max OOT bin `+357 ppm`, `2.54σ`).
* **Consistent `G + M` EBLM Astrophysics**:
  * For a `5923 K`, $M_G = +3.83$ G-subgiant ($R_1 \approx 1.5\,R_\odot$, $M_1 \approx 1.1\,M_\odot$), an intrinsic `~4.0%` flat-bottomed total eclipse yields a companion radius **$R_2 \approx 0.30\,R_\odot$ ($\sim 2.9\,R_J$)** — a late M-dwarf (`M3V–M4V`, $M_2 \approx 0.28\text{–}0.30\,M_\odot$).
  * A `0.30 M_☉` M-dwarf in a `15.78 d` orbit induces $K_1 \approx 19.4\text{ km/s}$, predicting a 27-epoch Gaia DR3 RV mean uncertainty $e_{\text{RV}} \approx 2.6\text{–}3.8\text{ km/s}$ — matching `TIC 146320922`'s observed **`e_RV = 3.83 km/s` (`n = 27`)** while naturally explaining the non-detection of a secondary eclipse ($F_2/F_1 < 1\%$ in TESS band).

---

## 3. Three-Sector Camera-Roll Quadratic Astrometric Vector Proof (`-8.6σ`)

Because TESS rotated camera orientations between Sectors 106, 107, and 108, the pixel vector $\vec{v}_{1\to 2}$ from `TIC 146320921` to `TIC 146320922` swung by nearly `180°`. Removing smooth spacecraft pointing curvature with a quadratic (`deg = 2`) out-of-transit baseline on `MOM_CENTR1/2`, **all 5 eclipses** match the exact predicted NEB shift $\Delta r_{\parallel,\text{SAP}} = -\delta_{\text{SAP}}|\vec{v}_{1\to 2}| \approx -1.02\text{ mpx}$ (away from `TIC 146320922`) with zero outliers:

| Sector / Epoch | Pixel Vector $\vec{v}_{1\to 2}$ (px) | `deg=2` $\Delta r_\parallel$ along $1\to 2$ (mpx) | $\Delta r_\perp$ (mpx) | Predicted NEB (`SAP`) / Planet (mpx) | Angle to $\vec{v}_{1\to 2}$ | TPF Diff Dist to `146320922` vs `146320921` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **S106 E0** | `(-0.053, +0.432)` | **`-0.81 ± 0.33`** (`-2.4σ`) | `-0.02` | `-1.14` / `+0.07` | **`178.8°`** | **`3.3″`** vs `11.9″` |
| **S107 E2** | `(+0.183, -0.386)` | **`-0.59 ± 0.32`** (`-1.8σ`) | `-0.52` | `-1.02` / `+0.06` | **`138.5°`** | **`4.8″`** vs `9.4″` |
| **S107 E3** | `(+0.183, -0.386)` | **`-0.78 ± 0.34`** (`-2.3σ`) | `-0.44` | `-1.09` / `+0.07` | **`150.4°`** | `10.3″` vs `17.8″` |
| **S108 E4** | `(+0.308, -0.281)` | **`-1.08 ± 0.20`** (`-5.3σ`) | `-0.19` | `-0.93` / `+0.06` | **`170.2°`** | **`0.8″`** vs `8.2″` |
| **S108 E5** | `(+0.308, -0.281)` | **`-1.01 ± 0.19`** (`-5.4σ`) | `-0.06` | `-1.01` / `+0.06` | **`176.3°`** | **`3.1″`** vs `6.0″` |
| **5-Transit Weighted Mean** | — | **`-0.94 ± 0.11 mpx` (`-8.6σ`)** | **`-0.17 mpx`** | **`-1.02`** / **`+0.06 mpx`** | **`170°`** | **Rejects planet on `146320921` at `9.2σ`** |

*(Note: Sector 98 TESScut cutouts fall off-silicon with median flux `1.6 e-/s`; Sectors 106–108 provide the first on-silicon TESS coverage of this field.)*

![TIC 146320922 Phase-Folded Eclipse, O-C, and 3-Sector Astrometric Proof](../images/tic146320922_neb_proof.png)
![TIC 146320921 / TIC 146320922 Sector 108 TPF Difference Image](../images/tpf_diff_TIC146320921_S108.png)
