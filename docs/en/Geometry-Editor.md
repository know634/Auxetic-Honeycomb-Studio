[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Geometry-Editor.md) · [FAQ](FAQ.md)

# Geometry Editor · custom cells and graded specimens

**03 Geometry Editor** offers the 32 planar architectures from Library38. Place a preset or sketch with points, lines, angles, circles, ellipses and arcs. Combine grid and object snaps with exact XY coordinates in mm.

<a id="super-array"></a>

## Super Array · construct design variants

![Linear, polar and UV patterns with variable thickness](../../assets/diagrams/super-array.svg)

Select a complete motif in Wire and choose **Super Array → Linear / Polar / UV**. Linear takes two points and allows signed spacing; Polar takes a base point and centre, can keep or rotate orientation, and does not duplicate the first instance at 360°. UV uses two independent translation vectors; an oblique grid remains available in manual mode. Counts include the source position. Linear and Polar provide per-cell rib-thickness multipliers; UV combines row and column multipliers or accepts an explicit instance multiplier matrix. Multipliers are positive and dimensionless. The section preview offers zoom/pan; Linear and orthogonal UV use actual section projection bounds when adaptive spacing is enabled. The resulting instances are independently editable; editing one cell after confirmation does not automatically reposition the others.

| Linear · linear law | Polar · exponential law | UV · row and column laws |
|---|---|---|
| [Preview](../../assets/views/editor114/linear.png) | [Preview](../../assets/views/editor114/polar.png) | [Preview](../../assets/views/editor114/uv.png) |

These Desktop 1.1.4 dialogs show thickness-multiplier functions and numeric previews for the three array modes. The **[1.1.4 sample](../../examples/geometry-editor/README.md)** is a graded re-entrant patch trimmed to six instances from a skewed 3 × 3 UV array. The geometry is an input to material/structural research, not a measured response.

<a id="rib-thickness"></a>

## Independent rib thickness at rib, cell and array levels

![Individual rib absolute thickness and multipliers at each enclosing level](../../assets/diagrams/rib-hierarchy.svg)

An **individual rib** is a line or curve that can have its own absolute thickness and form a material section. Its actual thickness is its absolute thickness $t_0$ multiplied by its own multiplier and those of every enclosing group. In the figure, rib, cell and array multipliers are $k_1$, $k_2$ and $k_3$, giving $t=t_0 k_1 k_2 k_3$. Groups carry multipliers, not separate absolute thicknesses. Changing a multiplier does not rescale the skeleton, coordinates or extrusion depth. Ungrouping preserves the actual thickness. Opening projects from earlier releases converts their previous thickness settings; retain an original copy if you need to open it in an older release.

Select an individual rib for **Absolute rib thickness** and **Rib thickness multiplier** (both field and slider). Select a cell group or entire array for its **Rib thickness multiplier**. Independent objects retain their own settings.

[![1.1.4 selected individual rib and independent thickness controls](../../assets/views/editor114/atom.png)](../../examples/geometry-editor/README.md)

## 006 · re-entrant hexagon with sinusoidal ribs

1. Choose **006 → Atlas → Place preset** on a blank canvas. Place at (0, 0). Double-click to enter the group.
2. Right-click the top line. Choose **Replace edge → Sine wave** and check the endpoint order. Other options include a circular arc, three-point parabola and three-point catenary.

The next two controls are shown in the archived 1.0 interface.

![006 · Replace edge](../../assets/views/s2.png)

3. Set **A = 2 mm, p = 0, q = 1**. One crest and one trough span the dashed 30 mm chord. Try p = 0.25 and q = 1.25 to move the peaks to the ends. Restore 0 and 1.

![006 · A, p, q](../../assets/views/s3.png)

4. Confirm the replacement. Entering a group preserves its parameters. The first internal structural edit releases whole-cell controls for this instance. Undo that edit to restore them.
5. Match the bottom edge separately. Align directions and translate the bottom up 20 mm to compare. Exit with Esc and select the entire group. Copies are independent, so finish both edges first.

![006 · 3 × 3](../../assets/wave.png)

Set each wall-forming individual rib to **1.2 mm** with all multipliers at 1 (or open the corresponding example supplied with Desktop). Choose **Super Array → UV**, **3 columns × 3 rows**, U = (25, 10), V = (0, 20) mm, with unit multipliers and manual spacing. Set depth = 10 mm and run **MakeWall**. Check for **one region and nine holes** in Section and inspect depth in ISO. Compare `GE-006-sine.auxjson` and `GE-006-array.auxjson` in Desktop.

Alt-click repeatedly to cycle through overlapping wires. A material union can hide duplicates. Check the skeleton before [export](Export-Formats.md). Arrays do not repair gaps. Custom curves can be exported as geometry but require independent external CAE modelling.

## Start from measured points

Import an ordered UTF-8 CSV through **Data curve**.

~~~csv
x,y
0,0
10,2
20,0
~~~

Use two or more finite points without consecutive duplicates. A polyline preserves each segment. Chord-length cubic interpolation passes through the points and allows X to reverse. Check for overshoot. Save the editable project before exporting.

## What changes the drawing?

1. **Select in Wire.** Read total centreline length, axis-aligned bounds and box area. The box centre can differ from the section centroid. The selected skeleton box has four corner, four edge-midpoint and one centre snap markers. Clearing the selection removes the overlay; markers are not manufactured geometry.
2. **Draw an outline.** Choose axis-aligned bounding box (AABB), minimum-area oriented bounding box (OBB) or convex hull. Each command creates an editable line group for the selection. A new group can change the next wall union. Undo or remove construction lines before measuring the part.

![One rotated wire and its three generated outlines](../../assets/diagrams/bounds.svg)

The dashed outline and corner dots show the new geometry. Values are envelope areas for a rotated example.

3. **Edit the model.** Set thickness and multiplier on selected individual ribs, or adjust the selected group multiplier. Depth is independent. One drag is one undo step. Run **MakeWall** for the whole drawing. Its summary counts connected regions, holes and net area.
4. **Try alternatives.** Select objects for a local calculation or clear the selection for the drawing. **View Cross-section Properties** can try thickness, depth and optional density without modifying the original project. For mixed thicknesses, enable a temporary uniform wall to try one value. During an update, the table may retain its previous values. Wait for completion to export the [report](Engineering-Reports.md).

![006 after MakeWall, archived 1.1.2 final properties](../../assets/views/section006-EN.png)

For analysis, toggle AABB, OBB, convex hull, centroid and axes, then use **Export SVG** or **Export DXF** when the final section is ready. These overlays are not selectable drawing geometry; the exported DXF has editable native entities. See the [graded cellular structure analysis example](../../examples/geometry-editor/README.md).

For cutting, the [section perimeter](Physical-Properties.md) includes hole boundaries. Check lead-ins, kerf, shared cuts and non-cutting moves in CAM.
