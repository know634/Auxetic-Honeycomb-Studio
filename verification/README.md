# Independent checks on recorded geometry

Companion to the [Auxetic Honeycomb Studio methods report](https://doi.org/10.5281/zenodo.25383597) by Genrong Xu, version 1.0.0 (2026). The DOI identifies the report. This snapshot contains the recorded geometry and the checks used in its examples.

From this folder use `python check.py` and `python -m unittest -v test_checks`. The two commands need only Python 3.10+ and create no models. Run on a copy if using `python check.py --save`.

* `inputs/plan.json` fixes the input pairs, directed chord, phase intervals, registration vector, thresholds and sample counts. Distances are in mm and angles in degrees. Phase is in cycles. Normalized orthogonality is dimensionless.
* `inputs/observations.json` contains measured 012 contact locations in one handed convention, sampled 006 paths, three paired boundaries before registration and the 3 × 3 section record. Unicode error strings record rejected inputs.
* `results/check.json` gives a CPython 3.12.16 reference. V1 checks full straight members of length 2ℓ. V2 records two endpoint residuals per curve. Only the waves receive pointwise comparisons with an independent analytic graph. V3 reverses the lower boundary and adds (0, 20) mm, then interpolates on cumulative segment length. The control replaces the second path by its chord. `V3_resolution` rows give segment count, maximum sampled difference in mm and fractional location at 801 stations. The reference has 8,192 segments.
* `V4_record_check_only` contains mm² and stored topology. This script cannot re-create the commercial geometry engine, check a solver mesh or validate a material.
* `results/catalogue.csv` lists one row per ID. D denotes a specified rule, F a reconstruction of a published motif, V a local variant and U unresolved correspondence. Numeric parameter fields mix lengths, angles, counts and ratios as indicated by their keys. Two-dimensional periods have a zero third coordinate. Historical V5 counts appear once per ID. Open the ID column as text to retain leading zeros.

The 19 automated tests exercise both the reference inputs and deliberate faults. They include reversed traversal, a shifted tangent, a changed interior point, a missing hole and an altered array transform. No AHS source, solver output or application runtime is required.

The catalogue_locator_and_scope field gives the release catalogue's comparison locator and the relevant geometric choice. A figure locator can identify the motif even when exact correspondence to the published specimen remains unresolved.

## Licensing

Copyright (c) 2026 Genrong Xu

- The MIT License in LICENSE-MIT.txt covers check.py and test_checks.py.
- The author's original documentation and data in this archive are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Third-party material remains subject to its own terms. AHS Desktop is separately licensed and is not included.
