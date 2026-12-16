# Review protocol for 2006.11111v4

Public edition of the original decision rules, including any pre-run amendment. The original fingerprints, revisions and dates are in [SOURCES.json](SOURCES.json). The numbered checks describe the initial analysis. They do not define the later sensitivity tests or the scope of the offline replay. S0 means a reporting detail, S1 a local discrepancy. V5 denotes the critique.

See [the numerical conventions](conventions.json).

## Original decision rules

~~~text
- Each printed number that rounds equal: `reproduced`. A mismatch at the printed precision: `not reproduced`, S0 (rounding or reading), unless it reverses a sign or a stated trend, which is an S1 review flag for V5.
- C2 range: reported; the Sect. 3 lower end 0.6 is checked against Salucci 0.58 only.
- C4 mass range: rule in `conventions.json` (factor 2 band); outside: S0 note.
- Documentary differences: S0 editorial note if confirmed.
~~~

## Current scope

Printed radius scaling and a later conditional comparison with the cited calibration. See [evidence and limitations](EVIDENCE.md) for subsequent checks. The packaged script verifies selected arithmetic on saved inputs only.
