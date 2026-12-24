[English home](../../README.md) · [中文首页](../../README.zh-CN.md)

# AHS Desktop 1.1.4 · Graded cellular architecture example / 梯度胞元结构算例

A public example of geometry preparation—not an experimental or numerical mechanical response. Actual outputs from the 1.1.4 development validation (Linux Qt offscreen); target release Windows x64. No Desktop software or source code is included.

来自 1.1.4 开发验证的实际产物（Linux Qt 离屏，目标 Windows x64），用于几何制备与表征演示，不是力学实验或仿真响应。本目录不包含桌面软件或工程源码。

## Files / 文件

| File | Purpose / 用途 |
|---|---|
| [GE-114-super-array.auxjson](GE-114-super-array.auxjson) | Editable project / 可编辑工程（Desktop 1.1.4） |
| [GE-114-section.svg](GE-114-section.svg) | Actual vector analysis drawing / 实际矢量分析图 |
| [GE-114-section.dxf](GE-114-section.dxf) | Actual DXF analysis drawing / 实际 CAD 分析图 |

![Actual Desktop 1.1.4 selected array](../../assets/views/editor114/group.png)

The project has six instance groups in a 3 × 2 grid; their factors in storage order are 0.8, 1.0, 1.2, 1.15, 1.3 and 1.5. The parent array multiplier is 1.0. Open in 03 Geometry Editor; select the parent, enter an instance, and select a wall-forming atomic rib to inspect absolute thickness and base multiplier independently. Old versions may not support this new group tree.

工程为 3 × 2 的六实例组，按存储顺序倍率为 0.8、1.0、1.2、1.15、1.3、1.5；父组倍率 1.0。在 03 画板打开，依次选择父组、进入实例并选择可成壁原子肋，可核对绝对肋厚及基础倍率。旧版不保证能读取该组树。

![Actual Desktop cross-section properties](../../assets/views/editor114/analysis.png)

## Geometry measurements / 几何读数

| Quantity / 指标 | Value / 数值 |
|---|---:|
| Net section area / 截面净面积 | 346.64390522 mm² |
| Convex hull area / 凸包面积 | 3166.403573898 mm² |
| Convex hull perimeter / 凸包周长 | 227.788533479 mm |
| Convex hull fill fraction / 凸包填充率 | ≈ 10.9476% |
| Closed section loops / 闭合截面轮廓 | 12 |

![Actual exported SVG rendered offscreen / 实际 SVG 离屏渲染](../../assets/views/editor114/svg-preview.png)

The DXF has R2018 format, mm units, original world XY coordinates, section loops, AABB, OBB, convex hull, centroid and axes, native centre POINT entities and separate annotation layers. The SVG uses editable paths and text. AABB and OBB may overlap in this aligned example; their centre definitions remain distinct. These are analysis drawings, not direct machine-ready cutting paths. For CAD scaling/offset operations and CAM preparation, isolate the desired geometry independently.

DXF 采用 R2018、mm 单位、原世界 XY 坐标、闭合截面轮廓、AABB、OBB、凸包、形心和轴线、原生中心 POINT 与独立标注层。SVG 使用可编辑轮廓及文本。本对齐样例的包围框可能重合，但中心的定义仍不同。分析图不直接作为上机切割刀路，CAD 缩放/偏移及后续 CAM 应隔离所需几何。

## Validation scope / 验证边界

The source-master record includes Linux Qt offscreen inspection, recursive thickness and migration checks, SVG XML checks, DXF read-back and entity/layer audits. This example is separate from the unchanged 1.1.0 research companion and its 36 public tests. Windows CAD NODE capture, target font rendering, actual machining and Abaqus response validation are not established by this example.

母版记录含 Linux Qt 离屏检查、倍率递归及迁移、SVG XML 检查、DXF 读回与实体图层审计。本样例与保持不变的科研复核 1.1.0 及 36 项公开测试彼此独立；不能替代 Windows CAD NODE 捕捉、目标字体渲染、实际加工或 Abaqus 响应验证。

[Geometry Editor](../../docs/en/Geometry-Editor.md) · [几何编辑器](../../docs/zh-CN/Geometry-Editor.md) · [Exchange formats](../../docs/en/Export-Formats.md) · [制造交换](../../docs/zh-CN/Export-Formats.md)
