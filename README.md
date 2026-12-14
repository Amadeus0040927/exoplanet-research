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
   - Pixel-level **TPF in-transit minus out-of-transit difference imaging**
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
- `docs/hunt_report.md` — Full Sector 109 (100% complete) & Sector 108 survey log and calibration report
- `docs/candidates/` — Peer-reviewed individual discovery & forensic vetting dossiers

## Key Findings

- **[HD 18646 (`HIP 13945` / `TIC 425178414` / `TIC 651969836`)](docs/candidates/HD18646_TIC425178414.md)** — Uncatalogued long-period eclipsing subsystem on `HD 18646 B` (S4 + S109 eclipses, Gaia DR3 RV scatter, astrometric centroid vector confirmation; `2+1+1` hierarchical quadruple).
- **[TYC 6440-73-1 (`TIC 88338227`)](docs/candidates/TYC6440-73-1_TIC88338227.md)** — Independent 5-sector confirmation & 373-day ephemeris refinement (`P = 12.4374839 ± 0.0000181 d`, grazing EB characterization; extending Kandipati 2026).
- **[Survey Log & Forensic Audits](docs/hunt_report.md)** — Complete Sector 109 (11,062/11,062 SPOC stars) and Sector 108 Batch 1 results, including honest pre-submission retractions of starspot/asteroid false positives.
