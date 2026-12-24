[AHS 桌面版](../../README.zh-CN.md) · [English](../en/Export-Formats.md) · [FAQ](FAQ.md)

# 按下游用途选择格式

![四种制造交换表达示意](../../assets/diagrams/formats.svg)

上图说明格式用途，实际文件读回差异见 [033 与 V10](Verification.md)。

保留 `.auxjson` 工程方便修改。在胞元工作台可选单胞、阵列或按装配基准定位的试件；在几何编辑器检查骨架，再用 MakeWall 成壁功能生成截面和实体。设计长度均用毫米。

- **DXF · CAD**　改中心线用骨架，切割用闭合轮廓。导入后核对比例、内环和重复边。
- **SVG · 制图**　矢量图可选骨架或截面。排版缩放后复查孔洞与物理尺寸。空间构型在 01 可用 DXF 和 SVG 输出带标记的 XY、XZ、YZ 投影。
- **STEP · 实体交换**　01 通过 CadQuery / OCCT 构造圆环、马蹄圆弧与空间杆件的解析曲面。021 和 026 保留采样折线。03 从采样截面拉伸。接收端复核小半径和深度。
- **STL · 切片**　二进制三角网格导入时选 mm。打印前检查连通性、薄壁、最小间隙及外形尺寸。

普通制造几何导出不带压板、标注或辅助线；截面分析导出是独立入口。022–025 保留独立刚片，打印前需设计真实铰链。大型空间阵列的 STEP 并集耗时耗内存，建议先试小阵列。接触、载荷和网格由 [02 的 Python 脚本](Simulation-Studio.md)处理。

<a id="analysis-export"></a>

## 截面分析导出（Desktop 1.1.4）

在几何编辑器打开「查看截面物理属性」，精算结束后导出 SVG 或 DXF。真实截面及孔洞始终存在；轴对齐包围盒（AABB）、最小面积定向包围盒（OBB）、凸包、相应中心、形心与轴线根据勾选输出。临时试算导出的是其最新精算结果，不修改画板。

[![六胞元试件的截面及几何参考域](../../assets/diagrams/graded-envelope-example-ZH.svg)](../../examples/geometry-editor/GE-114-section.svg)

- **SVG：** 矢量轮廓、透明底、可编辑文字，声明 Times New Roman 并提供后备字体，面向科研图件与二次排版。
- **DXF：** R2018，mm 单位、原始工程 XY 坐标。截面和包络线为可编辑闭合多段线；AABB/OBB 中心与形心为原生 POINT 实体。分析元素与标注使用独立图层。原生 TEXT 使用字体样式，目标 CAD 环境需有相应字体。
- **CAD/CAM：** 需要等比放大时可用 NODE 捕捉选定中心，以 SCALE 进行例如 1.05 倍缩放。这不是等距偏移；等距补偿应使用 CAD OFFSET。送入 CAM 前隔离所需 SECTION 轮廓，排除分析线和标注。割缝、容差、实际刀路另行处理。

[下载真实 SVG、DXF 与示例说明](../../examples/geometry-editor/README.md)。示例文件已检查 POINT 实体；实际 CAD 环境的捕捉操作仍需由使用者核对。
