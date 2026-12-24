# Auxetic Honeycomb Studio

[简体中文](README.zh-CN.md) · **Desktop 1.1.4** · Windows x64 · Library38 2.7.1 · Research companion 1.1.0

**Dedicated to mechanical metamaterials research.** Design parametric cells and graded cellular structures, characterize their geometry, prepare specimens, develop compression models and produce research figures.

AHS follows the **Attached Industrial Software** philosophy: specialist tools for mechanical metamaterials research that complement existing CAD, CAE and additive-manufacturing workflows through project files, drawings, solid models and scripts, rather than replacing those applications.

![AHS · Hexachiral centreline geometry becomes a finite solid with one ring highlighted](assets/cover.png)

| Start here | Direct access |
|---|---|
| **Get Desktop** | [Eligibility, licences and access](LICENSING.md) · [1.0 video walkthrough](https://www.bilibili.com/video/BV1ChUJzYEbs/) |
| **Explore the software** | [38-design atlas](docs/en/Library38.md) · [Guides](#guides) · [Desktop 1.1.4 highlights](#desktop-highlights) |
| **Research** | [Methods report v1.1.0](https://doi.org/10.5281/zenodo.25510373) · [All versions DOI](https://doi.org/10.5281/zenodo.25383596) · [Public verification](docs/en/Verification.md) |
| **Inspect actual outputs** | [A4 calculation sheets](docs/en/Engineering-Reports.md) · [Editable project, SVG and DXF](examples/geometry-editor/README.md) · [Changelog](CHANGELOG.md) |

This repository contains illustrated guides, sample reports and runnable research checks. The Windows application and its engineering source are [licensed separately](LICENSING.md).

## Three workspaces for mechanical metamaterials research

![Cell Studio prepares supported specimens for Simulation Studio. Both design workspaces support measurement and export.](assets/diagrams/research-workflow.svg)

- **01 [Cell Studio](docs/en/Cell-Studio.md)** · Choose a cellular architecture, adjust its parameters, build finite arrays and prepare supported specimens with compression platens.
- **02 [Simulation Studio](docs/en/Simulation-Studio.md)** · Prepare Abaqus/CAE compression modelling and post-processing scripts for supported specimens, or open a results CSV independently.
- **03 [Geometry Editor](docs/en/Geometry-Editor.md)** · Modify rib shapes and design graded or custom planar structures. Both design workspaces support geometric characterization and manufacturing export. Custom editor geometry requires a separately prepared external CAE model.

## Library38 · 38 parametric cellular architectures

[![Library38 · Eight families with 32 planar and six spatial geometries](assets/library.png)](docs/en/Library38.md)

**Library38 v2.7.1** groups 60 presets under 38 IDs. Open the atlas for dimensions, reference drawings, source notes and script coverage. Geometry alone cannot establish a negative Poisson’s ratio.

For [012 Hexachiral](docs/en/Library38.md#012), change a ring radius and watch both tangent contacts and the repeat spacing move. The construction below uses a 10 mm ring radius and 20 mm half-rib length. The contact along the horizontal repeat direction lies below the ring centre, illustrating the relationship between tangents and lattice vectors.

[![012 · Hexachiral contact, tangent bearing and lattice vectors](assets/diagrams/basis012.svg)](docs/en/Derivations.md)

## Geometric characterization and reproducible calculation reports

**012 · Hexachiral, literature preset (paper).** Set the ring centreline radius to 5 mm, half-rib length to 12.5 mm, rib thickness to 1.5 mm and extrusion depth to 25 mm. The horizontal repeat contact lies above the ring centre. Select a 3 × 3 finite array with half-rib boundary termination (half). In the properties window choose the array and select a quantity to inspect its equation, values and units.

![Desktop 1.1.2 · 012 finite array after calculation](assets/views/properties012-EN.png)

The array has **38 holes**. Material fills **18.2668%** of its axis-aligned bounding box and **21.6179%** of a periodic window. The reference domain and its boundary termination determine the fraction. A square-grid example makes this distinction explicit.

![002 · Three material fractions for one pitch and wall thickness](assets/diagrams/square002.svg)

**002 · 20 mm pitch, 1 mm wall.** The isolated frame gives 80/441, the periodic window 39/400 and the finite 2 × 2 patch 237/1681. Both numbers in each ratio are areas in mm². [Work through the three boundaries](docs/en/Physical-Properties.md).

### A4 reports · English and Chinese

[![Actual pages from the 012 calculation sheet and 033 summary](assets/reports/preview-EN.png)](docs/en/Engineering-Reports.md)

| [Sample reports](docs/en/Engineering-Reports.md) | English | 简体中文 |
|---|---|---|
| 012 · Hexachiral · 3 × 3 | [8 pages](examples/reports/012_Properties_EN.pdf) | [详细版 8 页](examples/reports/012_Properties_ZH.pdf) |
| 033 · Simple cubic · single cell | [2 pages](examples/reports/033_Summary_EN.pdf) | [摘要版 2 页](examples/reports/033_Summary_ZH.pdf) |

<a id="desktop-highlights"></a>

## Desktop 1.1.4 · Design and characterize graded cellular architectures

### Super Array — vary the architecture without redrawing each cell

[![Linear, polar and two-direction arrays with graded rib thickness](assets/diagrams/super-array.svg)](docs/en/Geometry-Editor.md#super-array)

Linear and polar arrays assign a rib-thickness multiplier to each repeated cell. Two-direction arrays (UV, defined by two translation vectors U and V) combine independent column and row multipliers or accept an explicit matrix. These tools prepare specimen designs with controlled rib-thickness gradients while keeping cell centreline dimensions unchanged. Linear and orthogonal UV spacing can adapt to actual material-section projections; touching projected envelopes do not guarantee material connectivity.

### Independent rib thickness for graded specimens

[![A 2 mm individual rib, rib multiplier 1.5, cell multipliers 0.5/1/1.5 and array multiplier 2 give actual thicknesses of 3/6/9 mm](assets/diagrams/rib-hierarchy.svg)](docs/en/Geometry-Editor.md#rib-thickness)

Each individual rib has an independent absolute thickness and a dimensionless rib-thickness multiplier. Cell groups and the entire array can also have independent multipliers. The actual thickness is the individual rib’s absolute thickness multiplied by its own multiplier and those of all enclosing groups. Adjust local thickness, cell-to-cell gradients or overall thickness without rescaling the centreline geometry, providing controlled geometric inputs for later mechanical comparisons.

[![Desktop 1.1.4 · selected graded array, rib-thickness multiplier and nine skeleton-box snap targets](assets/views/editor114/group.png)](examples/geometry-editor/README.md)

### Real section boundaries — measure the material, not just the wire

![V-rib section: material corners project beyond the unchanged centreline box](assets/diagrams/section-boundary.svg)

The axis-aligned bounding box (AABB) of the skeleton supports positioning and nine-point snapping. The section AABB follows the actual material, including projecting corners. A minimum-area oriented bounding box (OBB) and the convex hull provide different reference domains; the material centroid and principal axes describe the section’s area distribution. These quantities support geometric comparisons of finite specimens. [Read the definitions](docs/en/Physical-Properties.md#section-envelopes).

### Analysis drawings that continue into CAD and publication

[![Publication layout from the actual AHS 1.1.4 section export: distinct envelopes, centres and axes](assets/diagrams/graded-envelope-example.svg)](examples/geometry-editor/GE-114-section.svg)

| Actual Desktop 1.1.4 example | Reuse |
|---|---|
| [Editable graded UV project](examples/geometry-editor/GE-114-super-array.auxjson) | Open in Geometry Editor 1.1.4; adjust an individual rib or cell independently. |
| [Analysis SVG](examples/geometry-editor/GE-114-section.svg) | Vector section, selected overlays and editable labels for research figures. |
| [Analysis DXF](examples/geometry-editor/GE-114-section.dxf) | 1:1 mm world coordinates; closed section loops, named analysis layers and native centre POINT entities for CAD editing. |
| [Example notes and screenshots](examples/geometry-editor/README.md) | Actual outputs, parameters, geometry measurements and validation limits. |

Use CAD for subsequent scaling, offset and detailing; use CAM to decide kerf and toolpaths. Analysis DXF includes reference geometry and is **not** a machine-ready cutting file. Manufacturing export remains a separate path. See [exchange formats](docs/en/Export-Formats.md#analysis-export).

## Customize rib shapes and export specimen geometry

In the [006 re-entrant hexagon example](docs/en/Geometry-Editor.md), replace opposite straight ribs with matching sine curves, check the periodic seams and repeat the modified cell 3 × 3. Construct the material section at the specified rib thickness and extrude it to the desired depth.

![006 · One drawing from wire through MakeWall to a solid](assets/makewall.png)

MakeWall summarizes the material section of the entire drawing. **View Cross-section Properties** also supports a selected structure and temporary thickness, depth and density changes for comparing geometric alternatives without modifying the project. Read the results after calculation completes.

![Edited 006 section with nine holes, centroid and axes](assets/diagrams/section006.svg)

At t = 1.2 mm and d = 10 mm, one region contains nine holes. Net area is **780.450871 mm²** and the total contour length is **1269.731092 mm** before allowances and tool travel. The centroid is (25, 30) mm and the major principal axis is at −52.20256°. Extruding the section gives **7804.508709 mm³**.

[Choose an export format](docs/en/Export-Formats.md) · DXF for CAD paths, SVG for vector drawings, STEP for solid CAD and STL for slicing. Manufacturing geometry and analysis drawings with reference overlays are separate exports. The [033 read-back comparison](docs/en/Verification.md) shows how mesh resolution affects measured volume.

## Prepare a compression model in Abaqus/CAE

**005 · Double Arrowhead, 12 × 8.** Prepare a 12-column, 8-row compression specimen in Cell Studio. Review part, [material and section](docs/en/Material-Library.md), assembly, step, interaction, load and mesh. Abaqus/CAE preprocessing (Pre) model-generation scripts are supported for 49 of 60 presets. Four ideal-hinge and seven spatial-strut presets need separate modelling choices.

![005 · Material configuration in Simulation Studio 1.1.2](assets/views/simulation005-EN.png)

**Archived model · AHS 1.0 workflow, Abaqus/CAE 2026.** The saved model contains 135,360 specimen elements and 612 per platen, **136,584** in total. The record ends at model creation and saving. Data check, job submission and response validation remain separate steps. Abaqus requires its own licence.

![005 model saved in Abaqus/CAE 2026](assets/views/cae.png)

**Separate synthetic example · 2 × 2.** [Practise importing a CSV](docs/en/Simulation-Studio.md) and comparing force signs and work. The curves use synthetic data and have no connection to a solution of the 12 × 8 model.

## AI for Science · Reproducible geometry

AHS uses deterministic parametric geometry algorithms and requires no language model for daily operation. [AI-assisted research examples](docs/en/AI-assisted-Development.md) illustrate how to check double-arrowhead repeat spacing and trichiral tangent contacts. Public coordinates and equations also support independent checks without access to Desktop source code.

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

[Scope and evidence limits of the ten geometry checks (V1–V10)](docs/en/Verification.md). The DOI below identifies the published methods report, version 1.1.0.

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. [Methods report v1.1.0](https://doi.org/10.5281/zenodo.25510373) · [CITATION.cff](CITATION.cff)

## Access and contact

[Compare licences and get Desktop](LICENSING.md) · [Technical article and team directory](https://zhuanlan.zhihu.com/p/2118304742870995180) · [AHS 1.0 walkthrough](https://www.bilibili.com/video/BV1ChUJzYEbs/) · [Changelog](CHANGELOG.md)

Both Desktop licences cover study, teaching demonstrations and non-commercial research. Check third-party eligibility before ordering. The [four public checks and tests](verification/LICENSE-MIT.txt) use MIT. Original guides, figures and data use CC BY 4.0. Third-party rights remain with their holders.

[Genrong Xu](https://github.com/know634) · [ORCID 0009-0001-5149-4499](https://orcid.org/0009-0001-5149-4499) · [know634@foxmail.com](mailto:know634@foxmail.com)
