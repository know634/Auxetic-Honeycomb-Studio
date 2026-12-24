[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Derivations.md) · [FAQ](FAQ.md)

# Construction notes

Use [Library38](Library38.md) for drawings and the [catalogue](../../verification/results/catalogue.csv) for first-preset inputs, vectors and sources. Match both ID and preset. Two examples below can be checked by hand.

## 012 · Hexachiral

![012 · O, A, M](../../figures/hexachiral.png)

With centre O at the origin, let M be the midpoint of an internal common tangent and A its contact. OA and AM meet at 90° and have lengths r and ℓ in mm. Reflect O in M to locate the next centre.

$$
h=|OM|=\sqrt{r^2+\ell^2},\qquad D=2h,\qquad L=2\ell.
$$

Let u be the unit direction to that centre and J a 90° counterclockwise rotation. For one handedness the radial unit normal n and contacts are

$$
n=(r u-\ell Ju)/h,\qquad A=r n,\qquad B=D u-r n.
$$

Since u · n = r/h, (B − A) · n = 0. Reversing the sign of J mirrors the tangent. Rotate u in 60° steps for all six neighbours.

$$
T_1=(D,0),\qquad T_2=(D/2,\sqrt{3}D/2).
$$

![012 lower contact, tangent angle and lattice vectors](../../assets/diagrams/basis012.svg)

For r = 10, ℓ = 20 mm and u = (1, 0), A ≈ (4.47214, −8.94427) mm and T₂ ≈ (22.36068, 38.72983) mm. The bearing relative to u is arctan(r/ℓ) = 26.565°. The panel uses its own reference θ = arctan(ℓ/r) − 30° = 33.435°.

The construction illustrated above places the horizontal repeat contact below the ring centre. The [calculation report](Engineering-Reports.md) uses the literature preset (paper), which places this contact above the centre; reverse the sign of the term in J to obtain that direction. See [section integrals](Physical-Properties.md) for the next step.

## 006 · fixed endpoints

![006 · L = 30 mm](../../assets/wave.png)

For a directed chord of length L the local ordinate at phase s cycles is A sin(2πs). Between p and q cycles the rise is d. A positive span W requires q > p and |d| < L.

$$
d=A[\sin(2\pi q)-\sin(2\pi p)],\quad W=\sqrt{L^2-d^2},\quad \lambda=\frac{W}{q-p}.
$$

Subtract the initial ordinate, rotate by −atan2(d,W) relative to the chord and align the start. The endpoint vector (W,d) now follows the chord and has length L.

| L (mm) | A (mm) | p → q | d (mm) | λ (mm) | Rotation / 转角 |
|---:|---:|---:|---:|---:|---:|
| 30 | 2 | 0 → 1 | 0 | 30 | 0° |
| 30 | 2 | 0 → 0.75 | −2 | 39.91101 | +3.823° |

Align directions and translations before comparing equal fractions of arc length. The full wave and chord coincide at the ends and halfway yet differ by 2 mm at a quarter period. Try [V2 and V3](../../verification/README.md) or [edit a cell](Geometry-Editor.md).

![V3 · Seam residual and sampling resolution](../../figures/seam.png)

A straight neighbour and a matched wave share endpoints. Check the interior at equal arc-length fractions, then refine the sampling. The 8192-segment curve is a numerical reference.

## 001–038 · construction index


### Reference grids

- [001](Library38.md#001) **Hexagonal** · Regular hexagon, demonstration side · s · side length · [F1](<https://doi.org/10.1002/adem.201000140>)
- [002](Library38.md#002) **Square** · Square grid, demonstration pitch · s · side length · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)
- [003](Library38.md#003) **Triangular** · Opposed triangles in a rhombus · s · side length · [D1](<https://mathworld.wolfram.com/RegularTessellation.html>)
- [004](Library38.md#004) **Kagome** · Hexagon and two triangles · s · side length · [D1](<https://mathworld.wolfram.com/KagomeLattice.html>)

### Re-entrant cells

- [005](Library38.md#005) **Double Arrowhead** · Two slopes, flat array · α, β · rib slopes · [F1](<https://doi.org/10.3390/s23239544>) · [F2](<https://doi.org/10.1016/j.sna.2021.113218>)
- [006](Library38.md#006) **Re-entrant Hexagonal** · Rotated waist, optional side links · angle · waist inclination · [V1](<https://doi.org/10.1002/adem.201000140>)

### Connected stars

- [007](Library38.md#007) **STAR-3** · Three arms, separate links · tip · tip angle · [F1](<https://doi.org/10.1080/08927020500401139>)
- [008](Library38.md#008) **STAR-4** · Four arms, axial links · tip · tip angle · [F1](<https://doi.org/10.1080/08927020500401139>)
- [009](Library38.md#009) **STAR-6** · Six arms, triangular repeat · tip · tip angle · [F1](<https://doi.org/10.1080/08927020500401139>)

### Chiral networks

- [010](Library38.md#010) **Trichiral** · Local three-rib sign convention · r, ℓ · ring radius and half-rib · [V1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [011](Library38.md#011) **Tetrachiral** · Four inner tangents · r, ℓ · ring radius and half-rib · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [012](Library38.md#012) **Hexachiral** · Six inner tangents, aligned basis · r, ℓ · ring radius and half-rib · [D1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [013](Library38.md#013) **Anti-trichiral** · Three external contacts · r, ℓ · ring radius and half-rib · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [014](Library38.md#014) **Anti-tetrachiral** · Alternating square network · r, ℓ · ring radius and half-rib · [F1](<https://doi.org/10.1016/j.compscitech.2009.07.009>)
- [015](Library38.md#015) **Meta-trichiral** · Stepped four-ring motif · r · ring radius · [F1](<https://doi.org/10.1002/pssb.200777704>)
- [016](Library38.md#016) **Meta-tetrachiral** · Mixed inner and outer contacts · r · ring radius · [F1](<https://doi.org/10.1002/pssb.200777704>)
- [017](Library38.md#017) **Meta-hexachiral** · Opposite column handedness · r · ring radius · [F1](<https://doi.org/10.1002/pssb.200777704>)

### Curved ribs

- [018](Library38.md#018) **Triangular Horseshoe** · Arc pair on triangular grid · span · endpoint separation · [D1](<https://doi.org/10.1016/j.jmps.2016.02.012>)
- [019](Library38.md#019) **Kagome Horseshoe** · Six curved edges around a void · span · endpoint separation · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)
- [020](Library38.md#020) **Hexagonal Horseshoe** · Three arms on a hexagonal grid · span · endpoint separation · [F1](<https://doi.org/10.1016/j.jmps.2016.02.012>)
- [021](Library38.md#021) **Sinusoidal Honeycomb** · One wave per square-grid span · amp · wave amplitude · [F1](<https://doi.org/10.1016/j.eml.2017.09.012>)

### Rotating units

- [022](Library38.md#022) **Rotating Triangles** · Equilateral pair with shared pivot · opening · opening angle · [D1](<https://doi.org/10.1007/s10853-006-6339-8>)
- [023](Library38.md#023) **Rotating Squares** · Opposite square rotations · opening · opening angle · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)
- [024](Library38.md#024) **Rotating Rectangles I** · Like sides enclose each hole · opening · opening angle · [F1](<https://doi.org/10.1143/JPSJ.74.2866>)
- [025](Library38.md#025) **Rotating Rectangles II** · Alternating sides around holes · opening · opening angle · [D1](<https://doi.org/10.1143/JPSJ.74.2866>)

### Reinforced and compound cells

- [026](Library38.md#026) **Elliptic Ring Reinforcement** · Chosen ellipse ratio and width · ringWidth · ring wall width · [V1](<https://doi.org/10.3390/polym16213082>)
- [027](Library38.md#027) **Diagonal Cross Reinforcement** · United diagonal crossing · t · wall thickness · [V1](<https://doi.org/10.3390/polym16213082>)
- [028](Library38.md#028) **Diamond Reinforcement** · Four attached diamond tips · t · wall thickness · [F1](<https://doi.org/10.3390/polym16213082>)
- [029](Library38.md#029) **Internal Truss Reinforcement** · Two adjustable truss junctions · t · wall thickness · [V1](<https://doi.org/10.3390/polym16213082>)
- [030](Library38.md#030) **Self-similar Offset Reinforcement** · Concentric scaling and links · t · wall thickness · [V1](<https://doi.org/10.3390/polym16213082>)
- [031](Library38.md#031) **Branched Re-entrant Reinforcement** · Symmetric branches and ties · t · wall thickness · [V1](<https://doi.org/10.3390/polym16213082>)
- [032](Library38.md#032) **Re-entrant Double-arrow Honeycomb** · Tip to waist, variant uncertain · t · wall thickness · [U1](<https://doi.org/10.1016/j.tws.2026.115599>)

### Spatial lattices

- [033](Library38.md#033) **Simple Cubic** · Twelve cube edges · a · cube size · [D1](<https://doi.org/10.3390/ma12040635>)
- [034](Library38.md#034) **Body-centered Cubic** · Eight spokes from a centre · a · cube size · [F1](<https://doi.org/10.1016/j.ijmecsci.2012.12.004>) · [F2](<https://doi.org/10.4203/ccc.10.3.5>)
- [035](Library38.md#035) **Octet Truss** · Face-centred nearest neighbours · a · cube size · [D1](<https://doi.org/10.1016/S0022-5096(01)00010-2>)
- [036](Library38.md#036) **3D Double Arrowhead** · Orthogonal arrow planes, local pitch · d · strut diameter · [U1](<https://doi.org/10.1002/pssb.201600015>)
- [037](Library38.md#037) **3D Re-entrant** · Inset frame, direct links unresolved · d · strut diameter · [U1](<https://doi.org/10.4203/ccc.10.3.5>)
- [038](Library38.md#038) **3D Star-shaped** · Alternating star layers and braces · d · strut diameter · [V1](<https://doi.org/10.4203/ccc.10.3.5>)
