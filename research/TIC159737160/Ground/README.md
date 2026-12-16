# TIC 159737160 • Ground-based check

**No secure fourth event.** The 109.97517-day trial period remains unresolved. SuperWASP covers part of one useful night, but an approximately 3 ppt signal (0.3%) is below the precision of this check. The data do not rule it out.

## SuperWASP

The [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/docs/SuperWASPProcessing.html) lists 21,690 exposures for 1SWASP J175225.15+373422.0, about 0.5 arcsec from the TIC coordinates. The calculation uses S80 as epoch zero, seven cycles since S52, and a 4.69 h trapezoid with 0.5 h ramps. We treated HJD as UTC-based and applied the time-scale offset and the solar barycentric projection. All counts below use the nominal ephemeris. Positive depth indicates dimming.

| Observing date (UTC) | Cycle | Before | Inside | After |
|---|---:|---:|---:|---:|
| 2004-05-03 | −67 | 39 | 4 | 0 |
| 2008-07-20/21 | −53 | 0 | 104 | 41 |

Counts cover the ten hours on each side of the predicted center. The 2008 center is BJD (TDB) 2454668.47326 with a formal propagated uncertainty of 41 min, conditional on the cycle count and unchanging period. The 145 exposures span −2.06 to +3.55 hours. The missing pre-event baseline makes transparency trends hard to separate from egress.

Eight comparison stars were matched on IMAGEID. For the corrected TAMFLUX2 series with the comparison median removed, fitting a constant baseline gives **7.3 ± 7.4 ppt**. Adding a slope gives **22.6 ± 8.8 ppt**. For differential FLUX2 those estimates are **−2.2 ± 4.5** and **10.7 ± 5.8 ppt**. Errors group residuals into 30-minute blocks and omit model uncertainty. The nominal signal changes with detrending and assumed time. No reliable depth can be assigned. The data-release flag 32 denotes application of the TAMUZ correction. See [Butters et al. 2010](https://doi.org/10.1051/0004-6361/201015655).

[Timing windows](coverage.csv) · [Model comparisons](models.csv) · [Differential series](night.csv) · [Public query and data URLs](sources.csv)

## Other archives

- [ZTF](https://irsa.ipac.caltech.edu/docs/program_interface/ztf_lightcurve_api.html) returned no public light curve rows within 5.04 arcsec in this query. This says nothing about unqueried images.
- [KELT](https://exoplanetarchive.ipac.caltech.edu/docs/KELT.html) has a catalog entry about 4 arcsec away. The source association is uncertain. The retrieved N10 east raw and TFA files have 754 and 748 measurements, respectively, with none within ten hours of a predicted event. These are overlapping reductions. The west series was not verified.
- No ASAS-SN light curve was included. An attempted Sky Patrol web connection timed out.

The next discriminating measurement is precision photometry covering both shoulders of a predicted event. An independent measurement of the cycle count is still needed.
