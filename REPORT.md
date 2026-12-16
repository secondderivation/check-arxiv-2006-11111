# Fuzzy dark matter and dark matter halo cores

[2006.11111v4](https://arxiv.org/abs/2006.11111v4) · Review 0.1.0-rc1

**Partly reproduced.** The printed equations recover the quoted halo mass scale. The cited efficiency gives a smaller radius under matched halo masses and unit mass-to-light ratio.

**Limit:** The conversion from peak baryonic mass to present halo mass is unclear. The effect on any general exclusion remains unknown.

## Checked scope

- How the mass convention affects the predicted core radius · Printed radius scaling and a later conditional comparison with the cited calibration
- Technical finding — not externally confirmed · review-2 · Equation 7 and Moster et al. Table 8

Not checked: Individual halo histories, a population fit and a general dark matter exclusion

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Equations 6 to 9 — The printed relations recover the approximate halo mass scale of 5 to 10 billion solar masses at 300 pc. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Equation 7 and Moster et al. Table 8 — Under the stated comparison assumptions the stellar mass fractions have different denominators. At redshift eight the radii are 0.614 and 0.266 kpc. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-3: Calibration transfer — The intended conversion is unknown. A different effective normalization or peak mass mapping could change the absolute scale. | independent\_implementation | unresolved / inconclusive | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Calculate three radii for the saved central halo example at redshift eight. The full analysis and documentary observations are outside this replay.
