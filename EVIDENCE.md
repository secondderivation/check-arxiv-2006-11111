# How the mass convention affects the predicted core radius | Evidence and limits

[Reviewed preprint 2006.11111v4](https://arxiv.org/abs/2006.11111v4) · [Journal record](https://doi.org/10.3847/1538-4357/abb242) · [Source versions, input URLs and checksums](SOURCES.json)

The printed model at 300 pc gives about 9.5 and 4.97 billion solar masses at redshifts zero and eight. Equation 7 uses stellar mass divided by virial mass. [Moster et al., Table 8](https://arxiv.org/pdf/1705.05373v1#page=18) uses stellar mass divided by baryonic mass at peak halo mass. At equal peak and current masses the conversion requires a baryon fraction. For a 10¹⁰ solar mass central at redshift eight, with unit stellar mass-to-light ratio, the printed fit gives 0.614 kpc. Applying only a factor of 0.156 to the fraction gives 0.268 kpc. Using the full central fit gives 0.266 kpc. The factor 2.29 applies only to the conversion alone. A different mapping or an effective normalization could explain the difference. We have no evidence of an implementation error.

## Technical finding — not externally confirmed

Under the stated comparison assumptions the stellar mass fractions have different denominators. At redshift eight the radii are 0.614 and 0.266 kpc.

## What the code checks

Calculate three radii for the saved central halo example at redshift eight. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. Other comparisons are reported from the saved evidence.

[Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Individual halo histories, a population fit and a general dark matter exclusion remain outside the checked scope.
