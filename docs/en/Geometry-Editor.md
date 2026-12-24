[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Geometry-Editor.md) · [FAQ](FAQ.md)

# Geometry Editor · reshape a rib

**03** offers 32 planar starting shapes. Place a preset or sketch with points, lines, angles, circles, ellipses and arcs. Combine grid and object snaps with exact XY coordinates in mm.

<a id="super-array"></a>

## Super Array · construct design variants

![Linear, polar and UV patterns with variable thickness](../../assets/diagrams/super-array.svg)

Select a complete motif in Wire and choose **Super Array → Linear / Polar / UV**. Linear takes two points and allows signed spacing; Polar takes a base point and centre, can keep or rotate orientation, and does not duplicate the first instance at 360°. UV uses two independent translation vectors; an oblique grid remains available in manual mode. Counts include the source position. Linear and Polar provide per-instance multipliers; UV combines row and column factors or accepts final matrix entries. The section preview offers zoom/pan; Linear and orthogonal UV use actual section projection bounds when adaptive spacing is enabled. The resulting instances are independently editable; the array does not maintain a persistent spacing constraint after confirmation.

| Linear · 1.1.3 | Polar · 1.1.3 | UV · 1.1.3 |
|---|---|---|
| [Preview](../../assets/views/editor114/linear.png) | [Preview](../../assets/views/editor114/polar.png) | [Preview](../../assets/views/editor114/uv.png) |

These archived dialogs show the array capabilities introduced in 1.1.3. The entry and object model were unified in 1.1.4. The **[1.1.4 sample](../../examples/geometry-editor/README.md)** is a graded re-entrant patch trimmed to six instances from a skewed 3 × 3 UV array. The geometry is an input to material/structural research, not a measured response.

<a id="rib-thickness"></a>

## Rib thickness · one recursive rule

![Independent atom thickness and nested multipliers](../../assets/diagrams/rib-hierarchy.svg)

For a wall-forming atom with absolute width $t_0$, its effective width is $t_0$ times its own multiplier and every ancestor multiplier. A group has a multiplier only. Super Array creates a parent group with per-position child groups; it uses the same rule. Neither multipliers nor absolute thickness scale the skeleton or extrusion depth. Disbanding a normal group transfers its multiplier to its immediate children, preserving effective widths. Old inherited values are materialized on load; save a copy rather than overwriting an older project if backwards compatibility matters. The new tree is not guaranteed to open in earlier Desktop versions.

Select an atom for **Absolute Rib Thickness** and **Base Multiplier** (both field and slider). Select a group for its **Base Multiplier** only. There is no global rib thickness.

[![1.1.4 selected atom and independent thickness controls](../../assets/views/editor114/atom.png)](../../examples/geometry-editor/README.md)

## 006 · from a line to a wave

1. Choose **006 → Atlas → Place preset** on a blank canvas. Place at (0, 0). Double-click to enter the group.
2. Right-click the top line. Choose **Replace edge → Sine wave** and check the endpoint order. Other options include a circular arc, three-point parabola and three-point catenary.

The next two controls are shown in the archived 1.0 interface.

![006 · Replace edge](../../assets/views/s2.png)

3. Set **A = 2 mm, p = 0, q = 1**. One crest and one trough span the dashed 30 mm chord. Try p = 0.25 and q = 1.25 to move the peaks to the ends. Restore 0 and 1.

![006 · A, p, q](../../assets/views/s3.png)

4. Confirm the replacement. Entering a group preserves its parameters. The first internal structural edit releases whole-cell controls for this instance. Undo that edit to restore them.
5. Match the bottom edge separately. Align directions and translate the bottom up 20 mm to compare. Exit with Esc and select the entire group. Copies are independent, so finish both edges first.

![006 · 3 × 3](../../assets/wave.png)

Set each wall-forming atom to **1.2 mm** with all multipliers at 1 (or open the migrated example). Choose **Super Array → UV**, **3 columns × 3 rows**, U = (25, 10), V = (0, 20) mm, with unit multipliers and manual spacing. Set depth = 10 mm and run **MakeWall**. Check for **one region and nine holes** in Section and inspect depth in ISO. Compare `GE-006-sine.auxjson` and `GE-006-array.auxjson` in Desktop.

Alt-click repeatedly to cycle through overlapping wires. A material union can hide duplicates. Check the skeleton before [export](Export-Formats.md). Arrays do not repair gaps. Custom curves stay in 03.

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
2. **Draw an outline.** Choose AABB, minimum-area OBB or convex hull. Each command creates an editable line group for the selection. A new group can change the next wall union. Undo or remove construction lines before measuring the part.

![One rotated wire and its three generated outlines](../../assets/diagrams/bounds.svg)

The dashed outline and corner dots show the new geometry. Values are envelope areas for a rotated example.

3. **Edit the model.** Set thickness and multiplier on selected atoms, or adjust the selected group multiplier. Depth is independent. One drag is one undo step. Run **MakeWall** for the whole drawing. Its summary counts connected regions, holes and net area.
4. **Try alternatives.** Select objects for a local calculation or clear the selection for the drawing. **View Cross-section Properties** can try thickness, depth and optional density without writing back. For mixed thicknesses, enable a temporary uniform wall to try one value. During an update, the table may retain its previous values. Wait for completion to export the [report](Engineering-Reports.md).

![006 after MakeWall, archived 1.1.2 final properties](../../assets/views/section006-EN.png)

For analysis, toggle AABB, OBB, convex hull, centroid and axes, then use **Export SVG** or **Export DXF** when the final section is ready. These overlays are not selectable drawing geometry; the exported DXF has editable native entities. See the [new analysis example](../../examples/geometry-editor/README.md).

For cutting, the [section perimeter](Physical-Properties.md) includes hole boundaries. Check lead-ins, kerf, shared cuts and non-cutting moves in CAM.
