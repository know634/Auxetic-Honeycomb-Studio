# Auxetic Honeycomb Studio

[简体中文](README.zh-CN.md) · **Desktop 1.1.2** · Windows x64 · [Guides](#guides) · [Research](https://doi.org/10.5281/zenodo.25383596) · [Verification](docs/en/Verification.md) · [Get Desktop](LICENSING.md) · [Video](https://www.bilibili.com/video/BV1ChUJzYEbs/)

Design a cellular structure, measure its cross section and prepare a solid for 3D printing or a supported specimen for Abaqus/CAE.

![AHS · Hexachiral centreline geometry becomes a finite solid with one ring highlighted](assets/cover.png)

**Start here** · [Browse 38 designs](docs/en/Library38.md) · [Open a calculation sheet](examples/reports/012_Properties_EN.pdf) · [Run the checks](docs/en/Verification.md)

This repository contains illustrated guides, sample reports and runnable research checks. The Windows application and its engineering source are [licensed separately](LICENSING.md).

## Choose a workflow

![Cell Studio prepares supported specimens for Simulation Studio. Both design workspaces support measurement and export.](assets/diagrams/workflow.svg)

- **01 [Cell Studio](docs/en/Cell-Studio.md)** · Adjust a parametric cell and inspect an array. Send a supported specimen with platens to 02.
- **02 [Simulation Studio](docs/en/Simulation-Studio.md)** · Prepare a compression model or open a results CSV independently.
- **03 [Geometry Editor](docs/en/Geometry-Editor.md)** · Replace ribs and shape a custom planar part. Both 01 and 03 support measurement and manufacturing. Custom editor geometry stays outside the 02 script workflow.

## Library38 · From a tangent to a specimen

[![Library38 · Eight families with 32 planar and six spatial geometries](assets/library.png)](docs/en/Library38.md)

**Library38 v2.7.1** groups 60 presets under 38 IDs. Open the atlas for dimensions, reference drawings, source notes and script coverage. Geometry alone cannot establish a negative Poisson’s ratio.

For [012 Hexachiral](docs/en/Library38.md#012), change a ring radius and watch both tangent contacts and the repeat spacing move. The legacy S1 example uses a 10 mm radius and 20 mm half-rib. Its first horizontal contact lies below the centreline. The cover illustrates complete links within a hexagonal patch.

[![012 · Historical lower contact, tangent angle and basis vectors](assets/diagrams/basis012.svg)](docs/en/Derivations.md)

## Inspect a section and take the calculations with you

**012 · paper preset** · The first contact is above the centreline. Set r = 5, half-rib ℓ = 12.5, wall t = 1.5 and depth d = 25 mm. Choose a 3 × 3 array with half edges. In the properties window, switch from the cell to the array and select a row to inspect the equation, input values and units.

![Desktop 1.1.2 · 012 finite array after calculation](assets/views/properties012-EN.png)

The array has **38 holes**. Material fills **18.2668%** of its axis-aligned bounding box and **21.6179%** of a periodic window. Why do those values differ? Try a square grid where you can count every wall.

![002 · Three material fractions for one pitch and wall thickness](assets/diagrams/square002.svg)

**002 · 20 mm pitch, 1 mm wall.** The isolated frame gives 80/441, the periodic window 39/400 and the finite 2 × 2 patch 237/1681. Both numbers in each ratio are areas in mm². [Work through the three boundaries](docs/en/Physical-Properties.md).

### A4 reports · English and Chinese

[![Actual pages from the 012 calculation sheet and 033 summary](assets/reports/preview-EN.png)](docs/en/Engineering-Reports.md)

| [Sample reports](docs/en/Engineering-Reports.md) | English | 简体中文 |
|---|---|---|
| 012 · Hexachiral · 3 × 3 | [8 pages](examples/reports/012_Properties_EN.pdf) | [详细版 8 页](examples/reports/012_Properties_ZH.pdf) |
| 033 · Simple cubic · single cell | [2 pages](examples/reports/033_Summary_EN.pdf) | [摘要版 2 页](examples/reports/033_Summary_ZH.pdf) |

## Reshape a rib and prepare a solid

In [006](docs/en/Geometry-Editor.md) replace a straight rib with one sine cycle, match the opposite edge and repeat the edited unit 3 × 3. Select the wire for its length and bounds. Draw an editable AABB, OBB or convex hull when you need real construction lines. New groups participate in MakeWall.

![006 · One drawing from wire through MakeWall to a solid](assets/makewall.png)

The MakeWall summary covers the drawing. The properties window can isolate a selection and try thickness, depth and density without changing the model. Wait for the update notice to clear before reading new results.

![Edited 006 section with nine holes, centroid and axes](assets/diagrams/section006.svg)

At t = 1.2 mm and d = 10 mm, one region contains nine holes. Net area is **780.450871 mm²** and the total contour length is **1269.731092 mm** before allowances and tool travel. The centroid is (25, 30) mm and the major principal axis is at −52.20256°. Extruding the section gives **7804.508709 mm³**.

[Choose an export format](docs/en/Export-Formats.md) · DXF for CAD paths, SVG for vector drawings, STEP for solid CAD and STL for slicing. The [033 read-back comparison](docs/en/Verification.md) shows how mesh resolution affects measured volume.

## Prepare a compression model in Abaqus/CAE

**005 · Double Arrowhead, 12 × 8.** Return to Cell Studio for a supported specimen. Review part, [material and section](docs/en/Material-Library.md), assembly, step, interaction, load and mesh. The Pre script covers 49 of 60 presets. Four ideal-hinge and seven spatial-strut presets need separate modelling choices.

![005 · Material configuration in Simulation Studio 1.1.2](assets/views/simulation005-EN.png)

**Archived model · AHS 1.0 workflow, Abaqus/CAE 2026.** The saved model contains 135,360 specimen elements and 612 per platen, **136,584** in total. The record ends at model creation and saving. Data check, job submission and response validation remain separate steps. Abaqus requires its own licence.

![005 model saved in Abaqus/CAE 2026](assets/views/cae.png)

**Separate synthetic example · 2 × 2.** [Practise importing a CSV](docs/en/Simulation-Studio.md) and comparing force signs and work. The curves use synthetic data and have no connection to a solution of the 12 × 8 model.

## AI for Science

Can an assistant reproduce a double arrowhead without inventing coordinates? [Try 005 and 010](docs/en/AI-assisted-Development.md) with the licensed project constructors, then verify the horizontal pitch and arc tangencies. Daily use requires no language model.

<a id="guides"></a>

## Guides and examples

| Task | Guides |
|---|---|
| Build | [Library38](docs/en/Library38.md) · [Construction notes](docs/en/Derivations.md) · [Cell Studio](docs/en/Cell-Studio.md) |
| Measure | [Physical properties](docs/en/Physical-Properties.md) · [Engineering reports](docs/en/Engineering-Reports.md) |
| Manufacture | [Geometry Editor](docs/en/Geometry-Editor.md) · [Exchange formats](docs/en/Export-Formats.md) |
| Simulate | [Simulation Studio](docs/en/Simulation-Studio.md) · [Material Library](docs/en/Material-Library.md) |
| Reproduce | [Verification](docs/en/Verification.md) · [AI-assisted development](docs/en/AI-assisted-Development.md) · [FAQ](docs/en/FAQ.md) |

## Reproduce the research examples

The [companion 1.1.0](verification/README.md) includes [120 records](verification/inputs/matrix.csv) for 38 geometries and 60 presets. Each preset pairs a unit with an array. Run **36 tests** offline from the repository root with Python 3.10+ and its standard library.

~~~shell
cd verification
python check.py
python section_check.py
python -m unittest discover -v
~~~

[What V1–V10 establish](docs/en/Verification.md) · The archived README preserves its earlier citation note. Use the published DOI below for this revision.

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. [Methods report v1.1.0](https://doi.org/10.5281/zenodo.25510373) · [CITATION.cff](CITATION.cff)

## Access and contact

[Compare licences and get Desktop](LICENSING.md) · [Technical article and team directory](https://zhuanlan.zhihu.com/p/2118304742870995180) · [AHS 1.0 walkthrough](https://www.bilibili.com/video/BV1ChUJzYEbs/) · [Changelog](CHANGELOG.md)

Both Desktop licences cover study, teaching demonstrations and non-commercial research. Check third-party eligibility before ordering. The [four public checks and tests](verification/LICENSE-MIT.txt) use MIT. Original guides, figures and data use CC BY 4.0. Third-party rights remain with their holders.

[Genrong Xu](https://github.com/know634) · [ORCID 0009-0001-5149-4499](https://orcid.org/0009-0001-5149-4499) · [know634@foxmail.com](mailto:know634@foxmail.com)
