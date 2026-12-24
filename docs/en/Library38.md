[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Library38.md) · [FAQ](FAQ.md)

# Library38 · 38 starting geometries

![Library38](../../assets/library.png)

**v2.7.1** · 32 planar and 6 spatial cells. Dark lines show the first preset, pale lines show repeats. Spatial drawings are projections. Use [Cell Studio](Cell-Studio.md) for the library or [Geometry Editor](Geometry-Editor.md) for the planar subset.

**Read the source labels** · D specified construction · F reconstructed literature motif · V AHS geometric variant · U exact correspondence unresolved. Linked studies give context. A shape alone cannot establish a negative Poisson ratio.

The 60 presets include 49 supporting Abaqus/CAE preprocessing model-generation scripts (Pre), with four ideal-hinge and seven spatial-strut cases requiring independent modelling. Preset identifiers correspond to software options: atlas (atlas preset), paper (literature preset), legacy (previous example), with equal, trial and second denoting other named variants for particular cells. The count refers to [script generation](Simulation-Studio.md). [First-preset data](../../verification/results/catalogue.csv) use mm, degrees, ratios and counts.

[Reference grids](#001) · [Re-entrant cells](#005) · [Connected stars](#007) · [Chiral networks](#010) · [Curved ribs](#018) · [Rotating units](#022) · [Reinforced and compound cells](#026) · [Spatial lattices](#033)

[Check both scopes for every preset](Verification.md) · [Construction notes](Derivations.md)

## 1 · Reference grids

<a id="001"></a>

### 001 · Hexagonal · 2D

<img src="../../assets/atlas/001.png" width="256" alt="001 Hexagonal">

Regular hexagon, demonstration side · **s · side length**

Pre available · atlas · [F1](<https://doi.org/10.1002/adem.201000140>)

<a id="002"></a>

### 002 · Square · 2D

<img src="../../assets/atlas/002.png" width="256" alt="002 Square">

Square grid, demonstration pitch · **s · side length**

Pre available · atlas · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)

<a id="003"></a>

### 003 · Triangular · 2D

<img src="../../assets/atlas/003.png" width="256" alt="003 Triangular">

Opposed triangles in a rhombus · **s · side length**

Pre available · atlas · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)

<a id="004"></a>

### 004 · Kagome · 2D

<img src="../../assets/atlas/004.png" width="256" alt="004 Kagome">

Hexagon and two triangles · **s · side length**

Pre available · atlas · [D1](<https://mathworld.wolfram.com/KagomeLattice.html>)



## 2 · Re-entrant cells

<a id="005"></a>

### 005 · Double Arrowhead · 2D

<img src="../../assets/atlas/005.png" width="256" alt="005 Double Arrowhead">

Two slopes, flat array · **α, β · rib slopes**

Pre available · legacy / atlas · [F1](<https://doi.org/10.3390/s23239544>) · [F2](<https://doi.org/10.1016/j.sna.2021.113218>)

<a id="006"></a>

### 006 · Re-entrant Hexagonal · 2D

<img src="../../assets/atlas/006.png" width="256" alt="006 Re-entrant Hexagonal">

Rotated waist, optional side links · **angle · waist inclination**

Pre available · legacy / atlas · [V1](<https://doi.org/10.1002/adem.201000140>)



## 3 · Connected stars

<a id="007"></a>

### 007 · STAR-3 · 2D

<img src="../../assets/atlas/007.png" width="256" alt="007 STAR-3">

Three arms, separate links · **tip · tip angle**

Pre available · atlas · [F1](<https://doi.org/10.1080/08927020500401139>)

<a id="008"></a>

### 008 · STAR-4 · 2D

<img src="../../assets/atlas/008.png" width="256" alt="008 STAR-4">

Four arms, axial links · **tip · tip angle**

Pre available · legacy / atlas · [F1](<https://doi.org/10.1080/08927020500401139>)

<a id="009"></a>

### 009 · STAR-6 · 2D

<img src="../../assets/atlas/009.png" width="256" alt="009 STAR-6">

Six arms, triangular repeat · **tip · tip angle**

Pre available · atlas · [F1](<https://doi.org/10.1080/08927020500401139>)



## 4 · Chiral networks

<a id="010"></a>

### 010 · Trichiral · 2D

<img src="../../assets/atlas/010.png" width="256" alt="010 Trichiral">

Local three-rib sign convention · **r, ℓ · ring radius and half-rib**

Pre available · paper / legacy / atlas · [V1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="011"></a>

### 011 · Tetrachiral · 2D

<img src="../../assets/atlas/011.png" width="256" alt="011 Tetrachiral">

Four inner tangents · **r, ℓ · ring radius and half-rib**

Pre available · paper / legacy / atlas · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="012"></a>

### 012 · Hexachiral · 2D

<img src="../../assets/atlas/012.png" width="256" alt="012 Hexachiral">

Six inner tangents, aligned basis · **r, ℓ · ring radius and half-rib**

Pre available · paper / legacy / atlas · [D1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="013"></a>

### 013 · Anti-trichiral · 2D

<img src="../../assets/atlas/013.png" width="256" alt="013 Anti-trichiral">

Three external contacts · **r, ℓ · ring radius and half-rib**

Pre available · paper / legacy / atlas / second · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="014"></a>

### 014 · Anti-tetrachiral · 2D

<img src="../../assets/atlas/014.png" width="256" alt="014 Anti-tetrachiral">

Alternating square network · **r, ℓ · ring radius and half-rib**

Pre available · paper / legacy / atlas · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)

<a id="015"></a>

### 015 · Meta-trichiral · 2D

<img src="../../assets/atlas/015.png" width="256" alt="015 Meta-trichiral">

Stepped four-ring motif · **r · ring radius**

Pre available · equal / atlas · [F1](<https://doi.org/10.1002/pssb.200777704>)

<a id="016"></a>

### 016 · Meta-tetrachiral · 2D

<img src="../../assets/atlas/016.png" width="256" alt="016 Meta-tetrachiral">

Mixed inner and outer contacts · **r · ring radius**

Pre available · equal / atlas · [F1](<https://doi.org/10.1002/pssb.200777704>)

<a id="017"></a>

### 017 · Meta-hexachiral · 2D

<img src="../../assets/atlas/017.png" width="256" alt="017 Meta-hexachiral">

Opposite column handedness · **r · ring radius**

Pre available · equal / trial / atlas · [F1](<https://doi.org/10.1002/pssb.200777704>)



## 5 · Curved ribs

<a id="018"></a>

### 018 · Triangular Horseshoe · 2D

<img src="../../assets/atlas/018.png" width="256" alt="018 Triangular Horseshoe">

Arc pair on triangular grid · **span · endpoint separation**

Pre available · legacy / atlas · [D1](<https://doi.org/10.1016/j.jmps.2016.02.012>)

<a id="019"></a>

### 019 · Kagome Horseshoe · 2D

<img src="../../assets/atlas/019.png" width="256" alt="019 Kagome Horseshoe">

Six curved edges around a void · **span · endpoint separation**

Pre available · legacy / atlas · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)

<a id="020"></a>

### 020 · Hexagonal Horseshoe · 2D

<img src="../../assets/atlas/020.png" width="256" alt="020 Hexagonal Horseshoe">

Three arms on a hexagonal grid · **span · endpoint separation**

Pre available · legacy / atlas · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)

<a id="021"></a>

### 021 · Sinusoidal Honeycomb · 2D

<img src="../../assets/atlas/021.png" width="256" alt="021 Sinusoidal Honeycomb">

One wave per square-grid span · **amp · wave amplitude**

Pre available · atlas · [F1](<https://doi.org/10.1016/j.eml.2017.09.012>)



## 6 · Rotating units

<a id="022"></a>

### 022 · Rotating Triangles · 2D

<img src="../../assets/atlas/022.png" width="256" alt="022 Rotating Triangles">

Equilateral pair with shared pivot · **opening · opening angle**

Restricted · ideal hinge · atlas · [D1](<https://doi.org/10.1007/s10853-006-6339-8>)

<a id="023"></a>

### 023 · Rotating Squares · 2D

<img src="../../assets/atlas/023.png" width="256" alt="023 Rotating Squares">

Opposite square rotations · **opening · opening angle**

Restricted · ideal hinge · atlas · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)

<a id="024"></a>

### 024 · Rotating Rectangles I · 2D

<img src="../../assets/atlas/024.png" width="256" alt="024 Rotating Rectangles I">

Like sides enclose each hole · **opening · opening angle**

Restricted · ideal hinge · atlas · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)

<a id="025"></a>

### 025 · Rotating Rectangles II · 2D

<img src="../../assets/atlas/025.png" width="256" alt="025 Rotating Rectangles II">

Alternating sides around holes · **opening · opening angle**

Restricted · ideal hinge · atlas · [D1](<https://doi.org/10.1143/JPSJ.74.2866>)



## 7 · Reinforced and compound cells

<a id="026"></a>

### 026 · Elliptic Ring Reinforcement · 2D

<img src="../../assets/atlas/026.png" width="256" alt="026 Elliptic Ring Reinforcement">

Chosen ellipse ratio and width · **ringWidth · ring wall width**

Pre available · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="027"></a>

### 027 · Diagonal Cross Reinforcement · 2D

<img src="../../assets/atlas/027.png" width="256" alt="027 Diagonal Cross Reinforcement">

United diagonal crossing · **t · wall thickness**

Pre available · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="028"></a>

### 028 · Diamond Reinforcement · 2D

<img src="../../assets/atlas/028.png" width="256" alt="028 Diamond Reinforcement">

Four attached diamond tips · **t · wall thickness**

Pre available · atlas · [F1](<https://doi.org/10.3390/polym16213082>)

<a id="029"></a>

### 029 · Internal Truss Reinforcement · 2D

<img src="../../assets/atlas/029.png" width="256" alt="029 Internal Truss Reinforcement">

Two adjustable truss junctions · **t · wall thickness**

Pre available · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="030"></a>

### 030 · Self-similar Offset Reinforcement · 2D

<img src="../../assets/atlas/030.png" width="256" alt="030 Self-similar Offset Reinforcement">

Concentric scaling and links · **t · wall thickness**

Pre available · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="031"></a>

### 031 · Branched Re-entrant Reinforcement · 2D

<img src="../../assets/atlas/031.png" width="256" alt="031 Branched Re-entrant Reinforcement">

Symmetric branches and ties · **t · wall thickness**

Pre available · atlas · [V1](<https://doi.org/10.3390/polym16213082>)

<a id="032"></a>

### 032 · Re-entrant Double-arrow Honeycomb · 2D

<img src="../../assets/atlas/032.png" width="256" alt="032 Re-entrant Double-arrow Honeycomb">

Tip to waist, variant uncertain · **t · wall thickness**

Pre available · atlas · [U1](<https://doi.org/10.1016/j.tws.2026.115599>)



## 8 · Spatial lattices

<a id="033"></a>

### 033 · Simple Cubic · 3D

<img src="../../assets/atlas/033.png" width="256" alt="033 Simple Cubic">

Twelve cube edges · **a · cube size**

Restricted · spatial struts · atlas · [D1](<https://doi.org/10.3390/ma12040635>)

<a id="034"></a>

### 034 · Body-centered Cubic · 3D

<img src="../../assets/atlas/034.png" width="256" alt="034 Body-centered Cubic">

Eight spokes from a centre · **a · cube size**

Restricted · spatial struts · atlas · [F1](<https://doi.org/10.1016/j.ijmecsci.2012.12.004>) · [F2](<https://doi.org/10.4203/ccc.10.3.5>)

<a id="035"></a>

### 035 · Octet Truss · 3D

<img src="../../assets/atlas/035.png" width="256" alt="035 Octet Truss">

Face-centred nearest neighbours · **a · cube size**

Restricted · spatial struts · atlas · [D1](<https://doi.org/10.1016/S0022-5096(01)00010-2>)

<a id="036"></a>

### 036 · 3D Double Arrowhead · 3D

<img src="../../assets/atlas/036.png" width="256" alt="036 3D Double Arrowhead">

Orthogonal arrow planes, local pitch · **d · strut diameter**

Restricted · spatial struts · legacy / atlas · [U1](<https://doi.org/10.1002/pssb.201600015>)

<a id="037"></a>

### 037 · 3D Re-entrant · 3D

<img src="../../assets/atlas/037.png" width="256" alt="037 3D Re-entrant">

Inset frame, direct links unresolved · **d · strut diameter**

Restricted · spatial struts · atlas · [U1](<https://doi.org/10.4203/ccc.10.3.5>)

<a id="038"></a>

### 038 · 3D Star-shaped · 3D

<img src="../../assets/atlas/038.png" width="256" alt="038 3D Star-shaped">

Alternating star layers and braces · **d · strut diameter**

Restricted · spatial struts · atlas · [V1](<https://doi.org/10.4203/ccc.10.3.5>)
