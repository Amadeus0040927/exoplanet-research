# TIC 159737160 — Independent recovery and follow-up analysis

**Prior work and correction, 17 December 2026.** [Ved Wanjare (9 October 2026)](https://doi.org/10.5281/zenodo.23250851) reported the Sector 52 and 80 dips and listed 109.977 days among the possible periods. [Tannenbaum Media (faschian, 13 December 2026)](https://exofop.ipac.caltech.edu/tess/edit_obsnotes.php?id=159737160) reported a possible third dip in Sector 40 and a provisional period of 109.9751 ± 0.0005 days in ExoFOP observing note 487627. Our initial search missed these reports. We independently recovered the signals in the same TESS observations and tested how the choice of background, comparison stars and fitting limits affects the results. We also checked ground-based archives.

**Working hypothesis, 16 December 2026.** S52 and S80 show similar dips. Seven cycles between them imply 109.97517 d. S40 has a signal close to the predicted center, but its shape depends on the background and fitting assumptions. Ground-based data checked here do not establish a fourth event. The cycle count, source identity and companion type remain open.

- [TESS reanalysis](TESS.md) and [three-event figure](comparison.png)
- [Sector 40 follow-up](S40/README.md) and [image diagnostics](S40/diagnostics.png)
- [SuperWASP, KELT and ZTF coverage](Ground/README.md)

The S40 event was examined before selecting the seven-cycle hypothesis. It cannot serve as a blind prediction test. We withdraw the original single-event lower bound of 58.96 days. The initial 4.89 h S40 duration hit a fitting limit. Relaxing it gives 5.43 h in the same window. The data do not establish a planetary mass.

## Reproduction

From this directory use the repository Python environment (Python 3.12, NumPy, SciPy, Matplotlib, Astropy). Large archive inputs are omitted. Retrieve the FITS files named in [manifest.csv](manifest.csv) using [sources.csv](sources.csv) into data/ with the listed subdirectories. Also save exofop.json and gaia.csv there. Save the [TESSCut stamp](https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=268.104987&dec=37.572785&y=17&x=17&units=px&sector=40) as S40/tesscut.zip. For the ground check alone, download the FITS and TBL entries of [Ground/sources.csv](Ground/sources.csv) into Ground/ and use the committed events.csv. The ground check does not require the TESS downloads.

```sh
python verify.py
python repeat.py
python compare.py
python aliases.py
python diagnostic.py
python S40/check.py
python S40/check_bounds.py
python Ground/check_ground.py
```

The primary S40 check compares SHA-256 values with the manifest. Keep the committed manifest for verifying the original release. A new archive reduction can change the input hashes. The source of the TESS observations is MAST TESS-SPOC, QLP, TARS and TESSCut. SuperWASP and KELT series were retrieved from the NASA Exoplanet Archive. The study uses Gaia DR3 and ExoFOP-TESS metadata.
