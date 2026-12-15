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

## Project Structure

- `src/exoplanet_research/detector.py` — Detrending, matched-filter search, trapezoid fit, automated vetting
- `src/exoplanet_research/catalogs.py` — NASA Exoplanet Archive, ExoFOP CTOI, STScI MAST sector FITS fetcher
- `src/exoplanet_research/deep_vet.py` — Multi-sector search, TPF difference imaging, Gaia DR3 & SIMBAD checks
- `src/exoplanet_research/plotting.py` — 5-panel automated vetting diagnostic figures
- `src/exoplanet_research/cli.py` — CLI (`calibrate`, `hunt`, `deep-vet`)
- `docs/hunt_report.md` — Complete Sector 109–106 (100% each) survey log (47,854 SPOC targets) and calibration report
- `docs/candidates/` — Peer-reviewed individual discovery & forensic vetting dossiers
- `docs/submission_drafts.md` — Copy-paste-ready submission drafts for ExoFOP-TESS Notes, AAVSO VSX, and Planet Hunters TESS Talk

## Key Findings

- **[HD 18646 (`HIP 13945` / `TIC 425178414` / `TIC 651969836`)](docs/candidates/HD18646_TIC425178414.md)** — Uncatalogued long-period eclipsing subsystem on `HD 18646 B` (S4 + S109 eclipses, Gaia DR3 RV scatter, astrometric centroid vector confirmation; `2+1+1` hierarchical quadruple; [published on Planet Hunters TESS](https://www.zooniverse.org/projects/nora-dot-eisner/planet-hunters-tess/talk/2107/4202789)).
- **[CD-26 1162 B (`TIC 88481083`)](docs/candidates/CD-26_1162B_TIC88481083.md)** — Uncatalogued wide eclipsing hierarchical triple (`P = 3.46071 d`, 46 eclipses S105–S108, tidally locked RS CVn K-dwarf EB on 20.7″ / ~4,930 AU El-Badry 2021 companion; `-16.2σ` astrometric proof; corrects ExoMAST `S105–S107 TCE_1` host & half-period alias).
- **[TIC 146320922 (behind `TYC 5907-806-1` / `TIC 146320921`)](docs/candidates/TIC146320922_NEB_unmasking.md)** — Uncatalogued `P = 15.78428 d` `G + M` total-eclipse binary (`~4.0%` intrinsic depth, `RV = 43.39 ± 3.83 km/s`) unmasked via 3-sector quadratic astrometry (`-8.6σ`), resolving `ExoMAST S0107 TCE_1` (`7.8945 d` alias).
- **[TYC 6440-73-1 (`TIC 88338227`)](docs/candidates/TYC6440-73-1_TIC88338227.md)** — Independent 5-sector confirmation & 373-day ephemeris refinement (`P = 12.4374839 ± 0.0000181 d`, grazing EB characterization; extending Kandipati 2026).
- **[HD 221647 (`HIP 116315` / `TIC 254289060`)](docs/candidates/HD221647_TIC254289060.md)** — Uncatalogued bright nearby 7th-mag (`G = 7.35`, `66.8 pc`) long-period eclipsing `F8V` `SB2` (`3` clockwork `3.64%`, `5.71 hr` eclipses in S69/S96/S107; exact `2.000000 : 1` spacing → 8 allowed periods `P = 358.730 / n` d).
- **[CD-30 6 (`TIC 70788104` / `Blanco 1`)](docs/candidates/CD-30_6_Blanco1_TIC70788104.md)** — Uncatalogued long-period (`P ≥ 39.5 d`) eccentric (`e sin ω ≈ +0.121`) total-eclipse binary member of the young ~100 Myr Blanco 1 open star cluster (`8.15%`, `11.40 hr` S107 primary + TPF-verified `0.438%`, `8.94 hr`, `44σ` S106 secondary; `Gaia DR3 RVamp = 25.0 km/s`).
- **[TYC 7012-607-1 (`TIC 178153666`)](docs/candidates/TIC178153666_TYC7012-607-1.md)** — Unmasks 2026 long-period planetary candidate (`P = 21.379 d`, T. Ryan 2026, Zenodo) as an eccentric `2 + 1` grazing twin eclipsing triple (`φ_sec = 0.4281`, `e ≥ 0.113`) with direct 8-year detection of both **in-phase 3-body ETV** (`+14 min` jump S97→S106) and **monotonic dynamical apsidal precession** (`+9.94 ± 1.75 s/orbit`, `+5.7σ`).
- **[Survey Log & Forensic Audits](docs/hunt_report.md)** — 100% completion of Sectors 109 (`11,062`), 108 (`10,798`), 107 (`12,998`), and 106 (`12,996`) SPOC targets (**47,854 stars total**), including honest pre-submission retractions of starspot/asteroid/Earth-shine false positives.
