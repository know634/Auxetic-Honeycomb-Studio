[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Engineering-Reports.md) · [FAQ](FAQ.md)

# Read a calculation sheet

![Desktop PDF pages for 012 and 033](../../assets/reports/preview-EN.png)

These A4 PDFs were exported from Desktop 1.1.2 after the calculation finished. Open the files directly without installing Desktop.

| Scope | English | 简体中文 |
|---|---|---|
| 012 · 3 × 3 · 8 pages | [Calculations](../../examples/reports/012_Properties_EN.pdf) | [详细计算书](../../examples/reports/012_Properties_ZH.pdf) |
| 033 · Single cell · 2 pages | [Summary](../../examples/reports/033_Summary_EN.pdf) | [简明结果单](../../examples/reports/033_Summary_ZH.pdf) |

## 012 · Read the scope before comparing numbers

![012 in Desktop](../../assets/views/properties012-EN.png)

In [Cell Studio](Cell-Studio.md), choose the literature preset (paper), half-rib boundary termination (half) and a 3 × 3 array. Set the centreline radius to 5 mm, half-rib to 12.5 mm, wall to 1.5 mm and depth to 25 mm. The horizontal repeat contact lies above the ring centre. In the properties window choose the array. Select a row to read its formula and substitution. Match the preview and the final values before choosing the detailed report.

The array has 38 holes and net area 2443.176146 mm². Dividing by the array axis-aligned bounding box (AABB) area gives 18.2668%. The periodic calculation uses 135.732008 mm² inside 627.868418 mm², giving 21.6179%. The isolated cell area of 147.650442 mm² belongs to another scope.

## 033 · Check a volume

![033 volume and signed tetrahedra](../../assets/views/properties033-EN.png)

Choose the atlas preset, side 20 mm and rod diameter 1.4 mm. Select the current cell and the summary layout. Check 357.416791 mm³ against the isolated mesh in [V10 and the mesh check](Verification.md). A spatial summary omits unspecified planar cuts.

For [editor trials](Geometry-Editor.md), record the selection, temporary settings, units and reference domain with the project. A trial leaves the drawing unchanged. Wait for print and PDF to become available. Check warning text even after completion. See [equations and units](Physical-Properties.md).
