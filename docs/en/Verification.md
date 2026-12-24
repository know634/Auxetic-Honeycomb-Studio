[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Verification.md) · [FAQ](FAQ.md)

# Reproduce the geometry checks

[Methods report 1.1.0](https://doi.org/10.5281/zenodo.25510373) · [All versions](https://doi.org/10.5281/zenodo.25383596) · [Citation](../../CITATION.cff)

The [archived companion](../../verification/README.md) retains its citation note and original [checksum manifest](../../verification/SHA256SUMS). The archived README has a SHA-256 mismatch against the original manifest; the other 18 listed files previously matched. The archive and manifest are retained unchanged for provenance. Cite **10.5281/zenodo.25510373** for the published research companion 1.1.0. The Desktop observations in the extension are from 1.1.2.

## Start at the repository root

Python 3.10+ · standard library · offline · 36 tests

~~~shell
cd verification
python check.py
python section_check.py
python -m unittest discover -v
~~~

Compare the two JSON outputs with [check.json](../../verification/results/check.json) and [extension.json](../../verification/results/extension.json). For a first exercise, compare `V7_006.area` against 780.450871 mm², then sum `outer` and `inner`. The tests also inject faults in memory to exercise rejection paths.

| Check | What can be repeated here |
|---|---|
| V1 | Reconstruct the 012 tangent from vectors and compare contacts. Double the stored half-rib length for the full tangent. |
| V2 | Check replacement endpoints and selected interior samples. A full sine and a straight rib can agree at both ends. |
| V3 | Reverse and translate the lower edge by (0, 20) mm. Compare the seams at equal arc-length fractions. |
| V4 | Check stored topology and integrate [006](../../verification/inputs/section006.json). The legacy key `V4_record_check_only` remains. Regenerating the Boolean union requires the geometry tools. |
| V5 | Recorded geometric comparisons with the historical HTML atlas. The original comparison program is not included in the public companion. |
| V6 | Historical 005 script preparation and a separate CAE save. No solver run is reproduced. |
| V7 | Integrate 006 and [012](../../verification/inputs/chiral012.json) loops. Compare simple shapes and progressively refined polygonal annuli with analytic controls. |
| V8 | Compare 002 periodic windows and finite patches with square-grid identities. |
| V9 | Transform 006 contours and check centroid motion and invariant principal values. |
| V10 | Recompute differences from [exchange measurements](../../verification/inputs/exchanges.json). Re-exporting and reading CAD files requires the corresponding software. |

[Extension tolerances](../../verification/inputs/plan110.json) use the larger of an absolute floor and a relative term where specified. Area and second-moment floors are 10⁻⁸ mm² and 10⁻⁶ mm⁴. The relative term there is 10⁻¹⁰. Use stored precision for comparisons. The [original plan](../../verification/inputs/plan.json) covers earlier observations.

## 120 observations in 60 pairs

The [matrix](../../verification/inputs/matrix.csv) covers 38 IDs. Each preset pairs a unit with a finite array, 2 × 2 for 53 planar presets and 2 × 2 × 2 for seven spatial presets. Divide `material_raw` by `domain_raw` for the fraction. The finite fraction is lower in 52 pairs, higher in seven and unchanged in one. Those counts depend on preset and boundary choices. Agreement between geometry records cannot establish the mechanical response.

## 033 · What changes with resolution?

![Simple cubic wire, projected mesh and volume deficit relative to STEP](../../assets/diagrams/cubic033.svg)

The [864 triangles](../../verification/inputs/cubic033.json) give 357.4168 mm³. The STEP read-back gives 361.5194 mm³. For each [refinement level](../../verification/inputs/refine033.json), divide the volume shortfall by the STEP volume. From q = 12 to 96 it falls from about 4.49% to 0.071%. This comparison applies to this rod geometry and these surface definitions only.

[Physical properties](Physical-Properties.md) · [PDF samples](Engineering-Reports.md) · [Exchange formats](Export-Formats.md)
