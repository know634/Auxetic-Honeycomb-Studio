[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Physical-Properties.md) · [FAQ](FAQ.md)

# How much material is in the part?

Start with the boundary that answers your question. A laser follows contours, a balance measures mass and a periodic calculation samples a repeat. Each uses a different quantity.

## 002 · Three windows on one grid

![One square, a periodic window and a finite four-cell patch](../../assets/diagrams/square002.svg)

Pitch 20 mm, wall 1 mm, clear opening 19 mm. Areas below are in mm².

| Scope | Material area | Reference area | Fraction |
|---|---:|---:|---:|
| Isolated frame | 21² − 19² = 80 | 441 | 18.1406% |
| Periodic window | 20² − 19² = 39 | 400 | 9.7500% |
| Finite 2 × 2 | 41² − 4 × 19² = 237 | 1681 | 14.0988% |

The dashed window splits shared walls. The patch keeps its perimeter and counts the amber internal walls once. Take the union, clip to the chosen domain and divide by its measure. For uniform straight extrusion the depth cancels. With a dense homogeneous solid and massless voids, the resulting fraction f equals apparent density divided by solid density. Geometric porosity is 1 − f.

## 006 · From loops to mass

![Nine holes, centroid G and principal axes](../../assets/diagrams/section006.svg)

Use the [edited 3 × 3 array](Geometry-Editor.md), t = 1.2 mm, d = 10 mm. The [stored rings](../../verification/inputs/section006.json) run counterclockwise outside and clockwise around holes. Sum signed areas and unsigned lengths over every edge, including the closing edge.

$$
A=\tfrac12\sum_i(x_i y_{i+1}-x_{i+1}y_i),\qquad P=\sum_i\lVert p_{i+1}-p_i\rVert .
$$

One region with nine holes gives **780.450871 mm²**. Outer length 374.369566 mm plus inner length 895.361526 mm gives **1269.731092 mm**. Plan the toolpath separately. For straight extrusion, use the unrounded inputs.

$$
V=Ad,\qquad S=2A+Pd,\qquad m_{\mathrm{g}}=\rho_{\mathrm{g/cm^3}} V_{\mathrm{mm^3}}/1000 .
$$

Volume is 7804.508709 mm³ and exposed area is 14258.212664 mm². Specific surface S/V has units mm⁻¹. Supply the solid density before reporting mass.

## Which centre and which axis?

The axis-aligned bounding box (AABB) follows global axes. Its centre bisects the extreme coordinates. The minimum-area oriented bounding box (OBB) minimizes rectangle area over orientations. The centroid G weights every material patch by area. For first moments in mm³ referred to the original axes,

$$
Q_x=\int_A y\,dA=A\bar y,\qquad Q_y=\int_A x\,dA=A\bar x .
$$

Here G = (25, 30) mm. Set X = x − x̄ and Y = y − ȳ. Blue axes pass through G. With the positive product convention all second moments have units mm⁴.

$$
I_x=\int_A Y^2\,dA,\quad I_y=\int_A X^2\,dA,\quad I_{xy}=\int_A XY\,dA .
$$

$$
C=(I_x+I_y)/2,\quad R=\sqrt{((I_x-I_y)/2)^2+I_{xy}^2},\quad I_{1,2}=C\pm R .
$$

$$
\theta=\tfrac12\operatorname{atan2}(-2I_{xy},I_x-I_y).
$$

U corresponds to the larger moment I₁ = 577425.882233 mm⁴. Its angle is −52.20256° counterclockwise from +X, modulo 180°. V is perpendicular. When R ≤ 10⁻⁸ C, Desktop omits the principal direction because it is numerically indeterminate. The polar area moment Jₚ = Iₓ + Iᵧ generally differs from the torsion constant.

$$
i_x=\sqrt{I_x/A},\quad i_y=\sqrt{I_y/A},\quad W_{x\pm}=I_x/c_{y\pm},\quad W_{y\pm}=I_y/c_{x\pm}.
$$

Radii of gyration are lengths. Each c is the positive distance from the centroidal axis to the extreme fibre on the indicated side. The section moduli use mm³. These geometric quantities alone cannot establish strength or Poisson’s ratio.

## 033 · A spatial cell

For a closed consistently oriented triangle mesh use signed tetrahedral volumes and triangle areas. The three vertices of face f are a, b and c.

$$
V=\tfrac16\left|\sum_f a\cdot(b\times c)\right|,\quad S=\tfrac12\sum_f\lVert(b-a)\times(c-a)\rVert .
$$

The isolated mesh has volume 357.416791 mm³ and surface area 1018.780804 mm². In a periodic cube only 87.496871 mm³ falls inside 8000 mm³, giving 1.093711%. Planar moments require a specified cut. See [mesh refinement](Verification.md) and the [input values in the sample](Engineering-Reports.md).

<a id="section-envelopes"></a>

## Section envelopes and reference domains (Desktop 1.1.3–1.1.4)

![Exact mitered V-rib example illustrating skeleton and section AABBs](../../assets/diagrams/section-boundary.svg)

The selected skeleton AABB serves positioning; the **section AABB** is computed after wall construction and unions, including protruding corners. In the illustration, two ribs connect (−5, 10), (0, 0), (5, 10) mm. The exact mitered section has minimum Y of −1.118034 mm at 1 mm thickness and −2.236068 mm at 2 mm, although the skeleton minimum stays zero.

For the union of all material regions S, let H be its overall planar convex hull. Hull area and perimeter describe the outer envelope; holes are not hull inner loops, and gaps between separated regions may lie inside H. The hull fill fraction is 100 × A(S)/A(H) %. Use the relevant AABB, OBB, convex hull or periodic reference domain; they are not interchangeable. The two box centres and actual area centroid are distinct geometric definitions, even when they coincide by symmetry. Changing thickness changes the final section and thus may change all these readings.

The [1.1.4 example](../../examples/geometry-editor/README.md) includes a real exported section and analysis layers. In **View Cross-section Properties**, these are inspection overlays only; explicit drawing commands create construction geometry separately.
