[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Geometry-Editor.md) · [FAQ](FAQ.md)

# Geometry Editor · reshape a rib

**03** offers 32 planar starting shapes. Place a preset or sketch with points, lines, angles, circles, ellipses and arcs. Combine grid and object snaps with exact XY coordinates in mm.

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

Use **3 columns × 3 rows**, U = (25, 10), V = (0, 20) mm. Run **MakeWall** with t = 1.2 mm and depth = 10 mm. Check for **one region and nine holes** in Section and inspect depth in ISO. Compare `GE-006-sine.auxjson` and `GE-006-array.auxjson` in Desktop.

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

1. **Select in Wire.** Read total centreline length, axis-aligned bounds and box area. The box centre can differ from the section centroid. Clearing the selection removes the overlay.
2. **Draw an outline.** Choose AABB, minimum-area OBB or convex hull. Each command creates an editable line group for the selection. A new group can change the next wall union. Undo or remove construction lines before measuring the part.

![One rotated wire and its three generated outlines](../../assets/diagrams/bounds.svg)

The dashed outline and corner dots show the new geometry. Values are envelope areas for a rotated example.

3. **Edit the model.** Set rib thickness and depth with the main-panel sliders or fields. One drag is one undo step. For typed values, press Enter or use MakeWall. Run **MakeWall** for the whole drawing. Its summary counts connected regions, holes and net area.
4. **Try alternatives.** Select objects for a local calculation or clear the selection for the drawing. The properties window can try thickness, depth and optional density without writing back. For mixed thicknesses, enable a temporary uniform wall to try one value. During an update, the table may retain its previous values. Wait for completion to export the [report](Engineering-Reports.md).

![006 after MakeWall, final properties](../../assets/views/section006-EN.png)

For cutting, the [section perimeter](Physical-Properties.md) includes hole boundaries. Check lead-ins, kerf, shared cuts and non-cutting moves in CAM.
