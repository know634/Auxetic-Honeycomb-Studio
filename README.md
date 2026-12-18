# Auxetic Honeycomb Studio | Geometry checks

[简体中文](README.zh-CN.md) · Methods report 1.0.0 · Genrong Xu

**Research companion for AHS Desktop 1.0.0** · [Read the report on Zenodo](https://doi.org/10.5281/zenodo.25383597)

This repository contains the geometry checks and reference data. AHS Desktop is separately licensed and is not included.

**Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures**

A designer replaces one straight wall of a periodic honeycomb with a sine wave. The endpoints stay put. At the midpoint, even the old straight edge still coincides with the new curve. What happens between those three locations?

![At equal fractions of arc length the unmatched seam has two peaks. The adjacent graph compares segmentation errors.](figures/seam.png)

For this 30 mm edge the wave and its chord disagree by **2.000 mm** at one quarter and three quarters of the total path length. Matching copies agree to numerical precision on all three tested grids. The smaller graph on the right asks a different question. It compares each sampled wave with a finer 8,192-segment reference.

## Repeat the calculation

From this directory, use Python 3.10 or newer with the standard library.

~~~shell
cd verification
python check.py
python -m unittest -v test_checks
~~~

The checker reads fixed coordinates, writes JSON to the terminal and exits with an error if a required comparison fails. The optional `--save` flag replaces `results/check.json`. Compare residuals with the tolerances in `inputs/plan.json`. Floating-point roundoff and its peak location can vary.

| Check | What the companion reproduces |
|---|---|
| V1 | Predict the hexachiral contacts, bearing and periods independently from radius and half-length. |
| V2 | Check endpoint positions in six paths, the circular radius and the interior positions of two truncated waves. |
| V3 | Align three seam pairs, sample normalized arc length and introduce a straight neighbour as a negative control. |
| V4 | Inspect recorded array translations and section counts. Rebuilding the wall union requires the editor. |

![Two rings with a signed common tangent and half-ligament construction.](figures/hexachiral.png)

For the pictured case, the radius is 10 mm and the half-ligament is 20 mm. The two centres are 44.721360 mm apart. The displayed construction angle and the member bearing use different references.

## Files and interpretation

The [companion guide](verification/README.md) explains units and outputs. The [catalogue](verification/results/catalogue.csv) covers eight engineering groups and 38 IDs. It records the first preset and the basis of the construction. An ID alone says nothing about measured Poisson ratio.

The desktop application, its regression corpus and Abaqus are separately distributed. This companion contains no solver database. The 12 × 8 preprocessing record ends at a model save. The distinct 2 × 2 example in the paper uses synthetic histories. Neither establishes a validated mechanical response.

## Citation

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. Methods report, version 1.0.0. [https://doi.org/10.5281/zenodo.25383597](https://doi.org/10.5281/zenodo.25383597)

[Citation file](CITATION.cff) · [Author profile](https://github.com/know634) · [know634@foxmail.com](mailto:know634@foxmail.com)

## Licensing

The [MIT License](verification/LICENSE-MIT.txt) covers the two Python scripts. Original documentation, figures and data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party materials retain their respective terms.
