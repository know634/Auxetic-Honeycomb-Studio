# Auxetic Honeycomb Studio

[简体中文](README.zh-CN.md) · **Desktop 1.0.1** · Windows x64 · [38 cells](docs/en/Library38.md) · [Methods report](https://doi.org/10.5281/zenodo.25383597) · [Desktop licensing](LICENSING.md)

**Design cellular structures for 3D printing and finite element simulation.**

![AHS Desktop · 012 hexachiral lattice with a highlighted repeating unit](assets/cover.png)

Change a ring radius or reshape a rib without redrawing the entire honeycomb. AHS Desktop helps you build an array, give its walls thickness and prepare a solid for slicing. For compression studies, carry a supported specimen and its platens into Abaqus/CAE model setup.

This repository provides illustrated guides and runnable research checks. The Windows application and its source are licensed separately. [Compare individual and team licences](LICENSING.md).

- **3D printing** · Start with a [library cell](docs/en/Cell-Studio.md) or draw a custom profile in [Geometry Editor](docs/en/Geometry-Editor.md). Use MakeWall on the canvas and [export STL or STEP](docs/en/Export-Formats.md). No Abaqus installation required.
- **Simulation** · Send a supported Cell Studio specimen to [Simulation Studio](docs/en/Simulation-Studio.md). Review the material, contact, loads and mesh before generating an Abaqus/CAE script.

## What can I take into my next tool?

| Task | Reuse in AHS | Take away |
|---|---|---|
| Change dimensions | Cell rules, construction steps and repeat vectors | Editable `.auxjson` project |
| Prepare a part | Repeat the profile, set wall width and extrusion depth | DXF / SVG contours, STEP solid or STL mesh |
| Set up compression | Start from a supported specimen and review seven modules | Abaqus/CAE Python script |
| Compare runs | Read paired histories or an independent XY series | CSV workflow, figures and PDF |

## Pick a starting shape

[![Library38 · eight groups, IDs 001–038](assets/library.png)](docs/en/Library38.md)

**38 constructions · 8 families · 60 presets.** Start with a square grid as a reference, compare three kinds of chiral connections or inspect a spatial truss. Open the [illustrated catalogue](docs/en/Library38.md) for individual drawings, inputs, source links and script coverage. A catalogue entry describes geometry. Its mechanical response depends on the specimen and loading.

## Cell Studio · Follow the geometry of a ring and its six ribs

**012 / Hexachiral** · Set the centreline radius to 10 mm and half a rib to 20 mm. The full rib spans 40 mm. The centre spacing is 44.72136 mm. Try a radius of 15 mm with the same rib and the spacing becomes 50 mm. The two layouts now have different footprints even at the same cell count.

![012 · Cell Studio](assets/views/s1.png)

[Build the specimen in Cell Studio](docs/en/Cell-Studio.md) · [Derive the tangent points and periods](docs/en/Derivations.md)

## Geometry Editor · Draw a variation without rebuilding the cell

**006 / Re-entrant hexagon** · In Geometry Editor, select a straight rib and preview an arc, parabola, catenary or sine wave between its endpoints. Here both repeating edges receive the same 2 mm wave before the cell is copied.

![006 · straight edges, matched waves and nine repeats](assets/wave.png)

## MakeWall · From sketch to 3D printing

Try two wall thicknesses on the same array. Keep the centreline sketch, change the wall thickness and run **MakeWall** again. AHS builds the wall section across the array, so you can inspect the joints and openings without offsetting and trimming each rib by hand.

![006 geometry illustration showing the wire array, wall section with nine openings and extruded solid](assets/makewall.png)

*Geometry illustration based on the 006 desktop example. The 3 × 3 array has a 1.2 mm wall and a 10 mm extrusion depth.*

1. **Inspect the section.** This example has one continuous region and nine openings. After changing the thickness, check the narrowest opening and the joints.
2. **Choose the output.** Export the solid as **STL** for slicing or **STEP** for further CAD work. Choose **DXF** or **SVG** for 2D profiles.
3. **Preview the layers.** Import the STL in millimetres. Check overall dimensions, wall paths and gaps against your printer and material before printing.

Save the editable project to try another thickness later. Custom canvas geometry follows this manufacturing workflow independently of the compression module.

[Try the edge replacement](docs/en/Geometry-Editor.md) · [Choose DXF, SVG, STEP or STL](docs/en/Export-Formats.md)

## Simulation Studio · Prepare a compression model in Abaqus/CAE

**005 / Double Arrowhead** · This separate example starts in Cell Studio. A 12 × 8 specimen arrives in Simulation Studio with its platens. Choose a material card, check the loading direction and review the mesh before exporting Python.

![005 · AHS material card and prepared 12 × 8 specimen](assets/views/property.png)

Run the script in Abaqus/CAE 2026. The saved example contains **135,360 specimen elements** and **612 per platen**. You can inspect the assembly and revise the model before submitting a job.

![005 · generated model in Abaqus/CAE 2026](assets/views/cae.png)

**49 of 60 presets** support script generation. The example above ends at model creation. After your own run, use its paired Post script to extract CSV histories, plot force and displacement, review energy and export a PDF. The guide uses a **separate synthetic 2 × 2 dataset** to show the plotting tools.

[Seven modules and results](docs/en/Simulation-Studio.md) · [Explore seven titanium tables](docs/en/Material-Library.md)

## Getting AHS Desktop

[Compare licences and get Desktop](LICENSING.md) · [Demo and public team directory (Chinese)](https://zhuanlan.zhihu.com/p/2118304742870995180)

[know634@foxmail.com](mailto:know634@foxmail.com) · [Installation, compatibility and licensing FAQ](docs/en/FAQ.md)

On Windows x64, extract the release to its permanent folder. Initialize online once, then launch locally. If you move or rename the folder or a parent, extract a fresh copy and initialize again. Obtain Abaqus/CAE 2026 separately to run the modelling scripts. You can explore the geometry, export parts and read CSV files without it.

## Research companion

[Read the methods report](https://doi.org/10.5281/zenodo.25383597) · [Verification files](verification/README.md) · Python 3.10+ · 19 tests

<details>
<summary>Why can a shared edge match at both ends and still miss by 2 mm? Open the experiment and V1–V4 commands.</summary>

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

</details>

## Citation

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. Methods report, version 1.0.0. [https://doi.org/10.5281/zenodo.25383597](https://doi.org/10.5281/zenodo.25383597)

[Citation file](CITATION.cff) · [Author profile](https://github.com/know634) · [ORCID: 0009-0001-5149-4499](https://orcid.org/0009-0001-5149-4499) · [know634@foxmail.com](mailto:know634@foxmail.com)

## Licensing

The [MIT License](verification/LICENSE-MIT.txt) covers the two Python scripts. Original documentation, figures and data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party materials retain their respective terms.

[Licensing details](LICENSING.md) · [Changelog](CHANGELOG.md)
