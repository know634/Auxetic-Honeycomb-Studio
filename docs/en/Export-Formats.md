[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Export-Formats.md) · [FAQ](FAQ.md)

# Choose an exchange format

![Schematic examples of four exchange representations](../../assets/diagrams/formats.svg)

These sketches illustrate representation types. For measured read-back differences see [033 and V10](Verification.md).

Keep the `.auxjson` project for future edits. In Cell Studio choose a cell, array or prepared specimen. The specimen uses its assembly datum. In Geometry Editor, inspect the edited centreline geometry, then use MakeWall for section and solid output. All design lengths use millimetres.

- **DXF · CAD** — Choose wire for centreline editing or closed boundaries for cutting. Check the imported scale, inner loops and duplicate edges.
- **SVG · drawings** — Choose wire or section for vector diagrams. Check holes and physical size after scaling in a graphics tool. For spatial cells, 01 offers labelled XY, XZ and YZ projections in DXF and SVG.
- **STEP · solid CAD** — In 01, CadQuery / OCCT builds analytic surfaces for rings, horseshoe arcs and spatial rods. 021 and 026 retain sampled curves. In 03 the solid is extruded from a sampled profile. Inspect small radii and depth in the receiving CAD system.
- **STL · slicing** — Import the binary triangle mesh as mm. Inspect connectivity, thin walls, minimum clearance and overall dimensions before printing.

Ordinary manufacturing geometry exports omit platens, annotations and construction guides; the section analysis export is separate. Design real joints for 022–025 before printing separate ideal-hinge plates. Test a small array before a large spatial STEP union. For contact, loading and mesh settings use [02 and its Python script](Simulation-Studio.md).

<a id="analysis-export"></a>

## Cross-section analysis export (Desktop 1.1.4)

In Geometry Editor open **View Cross-section Properties**; after the final calculation, export SVG or DXF. The actual section and holes are always included. The axis-aligned bounding box (AABB), minimum-area oriented bounding box (OBB), convex hull, respective centres, material centroid and axes follow the selected overlays. Temporary calculations export their current final result, not modifications to the model.

[![Publication layout from the actual section export](../../assets/diagrams/graded-envelope-example.svg)](../../examples/geometry-editor/GE-114-section.svg)

- **SVG:** vector paths, transparent background, editable text with Times New Roman font declaration and fallback. For publications and subsequent layout.
- **DXF:** R2018, mm, original XY coordinates. Section and envelope loops are editable CAD polylines; AABB/OBB centres and centroid are native POINT entities. Analysis elements and annotations have separate named layers. TEXT uses an appropriate font style; the receiving CAD system must have the font.
- **CAD/CAM:** use NODE snap for a chosen centre, then e.g. SCALE by 1.05 if research preparation calls for a proportional enlargement. This is not uniform offset; use CAD OFFSET for equal-distance allowance. Isolate desired SECTION contours, excluding overlays and labels, before CAM. Kerf, tolerances and actual toolpaths require a separate process.

[Download real SVG and DXF and check the example notes](../../examples/geometry-editor/README.md). The sample files include verified POINT entities; confirm snapping in your receiving CAD application.
