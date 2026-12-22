# AHS 1.1.0 · Geometry verification companion

Genrong Xu · Methods Report v1.1.0 · 22 December 2026

Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures

## Reproduce the numerical examples

Extract the complete folder. Open a terminal in the directory containing this README. Use Python 3.10 or newer with its standard library. The programs run offline without Desktop, a solver or a package install.

    python check.py
    python section_check.py
    python -m unittest discover -v

The first two commands print JSON. No output files are changed unless you pass --save. The third runs 36 tests, including deliberate faults in memory. Reference output was generated with CPython 3.12.16. Compare quantities with the stated tolerances across platforms. The final digits of trigonometric operations can vary. SHA256SUMS covers the distributed files except itself.

## Follow one example

Open inputs/section006.json. The three levels are regions, rings and XY vertices. Each ring repeats its first point once. The first ring is counterclockwise and the remaining rings clockwise. The ten rings of this 3 × 3 drawing enclose one region and nine holes. Applying signed triangle quadrature gives 780.450871 mm². Summing all outer and inner segments gives 1269.731092 mm. For a 10 mm straight extrusion, use the area times depth for volume and twice the area plus perimeter times depth for surface area. The perimeter excludes allowances for the cutting tool and travel between loops.

The original V4 field name V4_record_check_only remains in results/check.json for compatibility. The new check integrates the stored boundaries before accepting the recorded area. results/extension.json gives the full quadrature results. Both checks use the same supplied boundaries. Regenerating their geometric union is a separate operation.

## File guide

| File under inputs | Meaning |
|---|---|
| plan.json and observations.json | Original Desktop 1.0.0 tangent, curve, seam and section records. V1 uses full ligaments of length twice the stored half-length. V2 checks endpoints and selected interiors. V3 reverses the lower boundary, shifts it by (0,20) mm and compares paths at equal fractions of arc length. V4 uses the 006 drawing described above. |
| plan110.json | Extension settings, tolerance floors, relative terms, window origins and rigid motions. Lengths use mm. Angles use degrees and phase uses cycles. |
| measurements.json | Desktop 1.1.2 observations for V7–V10. Editor data refer to the 006 example with replaced ribs. The 012 example uses the paper preset, upper first contact for a horizontal repeat, half edges and a 3 × 3 patch. The 033 example uses the isolated atlas cube and a periodic clip. |
| section006.json and chiral012.json | Boundary coordinates in mm. See Section 10 and Appendix D. The 006 editor drawing is distinct from the catalogue preset. |
| matrix.csv | One row per ID, preset and scope. Keep ID as text. Parameters and settings are JSON. Angles are in degrees. Counts and ratios have no units. Dimensions are in mm. Size gives repeat counts. A planar array has one layer. |
| cubic033.json | 424 XYZ vertices in mm and 864 oriented, zero-based triangles from the STL. The script checks edge pairing, surface and volume by projected heights. |
| exchanges.json and refine033.json | Measured STL and STEP readbacks and a separate mesh refinement series. A reader can check residuals and the convergence trend. Native files and the CAD kernel are outside this archive. |

The matrix has 60 presets across 38 IDs. Every pair includes the unit and the finite array. Divide material_raw by domain_raw for a fraction and multiply by 100 for fill_%. Both measures are in mm² for dim=2 and mm³ for dim=3. For a unit row, area and volume describe the isolated geometry while the fraction measures the clipped periodic union. Finite arrays retain the specified boundary settings and use their AABB without compression plates. A missing planar quantity for a spatial body is marked N/A. Status records the application warning state. Matrix agreement measures regression coverage. Analytic controls are reported separately.

In results/extension.json, gx and gy denote centroid coordinates in mm. The fields ix, iy, xy, i1 and i2 use mm⁴ and the positive product convention. Outer and inner boundary lengths use mm. V8 rows give repeat count, material area, envelope area and fraction. V9 lists absolute residuals. V10 reports relative change from the nominal volume or surface. The refinement comparison instead uses the STEP quantity as denominator.

In results/catalogue.csv, D denotes a defined rule, F a reconstructed motif, V a local variant and U unresolved correspondence. The locator describes the source and the choice made for this implementation. The original V5 counts and the V6 application records are historical. These programs do not rerun a proprietary harness or Abaqus. The report makes no claim of validated compression response.

## Licensing and attribution

Copyright (c) 2026 Genrong Xu.

The MIT License in LICENSE-MIT.txt covers check.py, section_check.py, test_checks.py and test_section.py. The author's original data and documentation in this archive are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit the author and report version, link the license and indicate changes. Third-party rights remain with their holders. AHS Desktop is separately licensed and is excluded.

When citing this verification companion, please reference [Methods Report v1.1.0](https://doi.org/10.5281/zenodo.25510373). The [original report (v1.0.0)](https://doi.org/10.5281/zenodo.25383597) remains available for historical reference. The [Concept DOI](https://doi.org/10.5281/zenodo.25383596) provides a persistent entry point to the latest published version and the complete version history.