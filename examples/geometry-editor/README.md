[English home](../../README.md) · [中文首页](../../README.zh-CN.md)

# AHS Desktop 1.1.4 · Graded cellular architecture example / 梯度胞元结构算例

A finite, asymmetric arrangement of six separate re-entrant cells for comparing rib-thickness gradients and geometric reference domains. The project and analysis files are actual AHS Desktop 1.1.4 outputs. They demonstrate geometry preparation and characterization, not experimental or simulated mechanical response.

本算例采用六个相互独立的内凹胞元组成的非对称梯度结构，展示肋厚调节、材料截面和不同参考域的几何表征。工程和分析文件为 AHS Desktop 1.1.4 实际产物，不代表实测或仿真的力学响应。

## Files / 文件

| File | Purpose / 用途 |
|---|---|
| [GE-114-super-array.auxjson](GE-114-super-array.auxjson) | Editable project / 可编辑工程（Desktop 1.1.4） |
| [GE-114-section.svg](GE-114-section.svg) | Actual vector analysis drawing / 实际矢量分析图 |
| [GE-114-section.dxf](GE-114-section.dxf) | Actual DXF analysis drawing / 实际 CAD 分析图 |

## Geometry design / 几何设计

![Desktop 1.1.4 selected graded array: the rib thickness multiplier controls its entire set of cells.](../../assets/views/editor114/group.png)

[中文实机界面](../../assets/views/editor114/group-ZH.png)

The specimen contains six re-entrant cells retained from a 3 × 3 two-direction array. Individual ribs have 1 mm absolute thickness; each cell is rotated 35°. U = (25, 25) mm and V = (0, 33) mm define the column and row translations. The array-wide multiplier is 1.0. The table identifies each retained multiplier by its cell translation, relative to the initial cell at (0, 0).

该试件由 3 × 3 二维阵列保留六个内凹胞元得到。基础肋单元的绝对肋厚为 1 mm，胞元旋转 35°；列向量 U = (25, 25) mm，行向量 V = (0, 33) mm。整体肋厚倍率为 1.0。下表以初始胞元所在位置 (0, 0) 为基准，标出各保留胞元的平移量及实际肋厚。

| Cell position / 胞元位置 | Translation / 平移量 (mm) | Rib thickness multiplier / 肋厚倍率 | Actual rib thickness / 实际肋厚 (mm) |
|---|---:|---:|---:|
| Row 1, column 1 / 第 1 行第 1 列 | (0, 0) | 0.70 | 0.70 |
| Row 1, column 2 / 第 1 行第 2 列 | (25, 25) | 1.00 | 1.00 |
| Row 1, column 3 / 第 1 行第 3 列 | (50, 50) | 1.50 | 1.50 |
| Row 2, column 1 / 第 2 行第 1 列 | (0, 33) | 0.85 | 0.85 |
| Row 2, column 2 / 第 2 行第 2 列 | (25, 58) | 1.20 | 1.20 |
| Row 3, column 1 / 第 3 行第 1 列 | (0, 66) | 1.00 | 1.00 |

Open the project in Geometry Editor 1.1.4. Select the entire array, then enter a cell group and select an individual rib to inspect its absolute thickness and rib-thickness multiplier. Prior versions may not support this project format.

在 1.1.4 几何编辑器中打开工程，可选中整体阵列、进入任一胞元组，并选中单根肋检查绝对肋厚与肋厚倍率。旧版本可能不支持该工程格式。

![Desktop 1.1.4 analysis: net area, section envelopes and inertia axes](../../assets/views/editor114/analysis.png)

[中文截面分析界面](../../assets/views/editor114/analysis-ZH.png)

## Geometry measurements / 几何读数

| Quantity / 指标 | Value / 数值 |
|---|---:|
| Net section area / 截面净面积 | 500.000000509 mm² |
| Convex hull area / 凸包面积 | 4405.722729223 mm² |
| Convex hull perimeter / 凸包周长 | 267.586871632 mm |
| Convex hull fill fraction / 凸包填充率 | ≈ 11.3489% |
| Closed section loops / 闭合截面轮廓 | 12 |
| AABB dimensions / AABB 尺寸 | 78.325115 × 92.249321 mm |
| OBB dimensions / OBB 尺寸 | 95.443272 × 67.239901 mm |
| OBB orientation / OBB 方向 | 44.572597° |
| AABB centre / AABB 中心 | (25.276485, 33.147473) mm |
| OBB centre / OBB 中心 | (8.922188, 41.928894) mm |
| Material centroid / 材料形心 | (20.800000, 42.184000) mm |
| Principal axis U / 惯性主轴 U | −41.612069° |

![Cross-section and reference domains derived from the actual exported SVG / 基于实际 SVG 的截面与参考域](../../assets/diagrams/graded-envelope-example.svg)

[中文科研分析图](../../assets/diagrams/graded-envelope-example-ZH.svg)

The DXF uses R2018 format, mm units and the original project XY coordinates. It contains section loops, an axis-aligned bounding box (AABB), a minimum-area oriented bounding box (OBB), a convex hull, centroid and axes, native centre POINT entities and separate annotation layers. The SVG uses editable paths and text. In this asymmetric patch AABB, OBB and convex hull are visibly different domains; their supporting edges may touch the same boundary points. All three centres are separated by more than 10 mm. The publication-layout figure copies the actual SVG geometry and places the readouts in a separate column; the linked SVG and DXF are the original, unmodified AHS exports. These are analysis drawings, not direct machine-ready cutting paths. For CAD scaling/offset operations and CAM preparation, isolate the desired geometry independently.

DXF 采用 R2018、mm 单位、原始工程 XY 坐标、闭合截面轮廓、轴对齐包围盒（AABB）、最小面积定向包围盒（OBB）、凸包、形心和轴线、原生中心 POINT 与独立标注层。SVG 使用可编辑轮廓及文本。本非对称算例的 AABB、OBB、凸包形状明显不同，支撑边可在边界点相切或局部共线。三个中心两两距离均超过 10 mm。科研排版图保留实际 SVG 几何，将读数单独置于侧栏；可下载的 SVG 和 DXF 均为 AHS 原始导出文件。分析图不直接作为上机切割刀路，CAD 缩放/偏移及后续 CAM 应隔离所需几何。

## Validation scope / 验证边界

The project and original analysis exports represent actual geometry. The published screenshots were captured from Desktop 1.1.4 with the updated UI on Linux/Qt; the target Desktop distribution is Windows x64. Previous SVG and DXF checks independently verified the section contours, numerical measurements and native centre-point entities. The example is distinct from the public research companion 1.1.0 and its 36 tests. Actual Windows CAD snapping, manufacturing and Abaqus mechanical response have not been validated by these files.

工程与原始分析导出均为实际几何。实机界面使用更新后的 Desktop 1.1.4 在 Linux/Qt 离屏环境截取，桌面版目标平台仍为 Windows x64。既有 SVG 和 DXF 检查独立核对了闭合轮廓、几何读数及原生中心点实体。本算例独立于公开研究配套 1.1.0 及其 36 项测试，未验证 Windows CAD 实际捕捉、加工结果或 Abaqus 力学响应。

[Geometry Editor](../../docs/en/Geometry-Editor.md) · [几何编辑器](../../docs/zh-CN/Geometry-Editor.md) · [Exchange formats](../../docs/en/Export-Formats.md) · [制造交换](../../docs/zh-CN/Export-Formats.md)
