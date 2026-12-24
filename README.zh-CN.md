# Auxetic Honeycomb Studio

[English](README.md) · **Desktop 1.1.4** · Windows x64 · Library38 2.7.1 · 研究复核配套 1.1.0

**专注力学超材料研究。** 从参数化胞元设计、梯度结构构造和几何表征出发，辅助制备试件、建立压缩仿真模型及整理研究图件。

AHS 的产品理念是**伴随式工业软件（Attached Industrial Software）**：为力学超材料研究提供专用工具，并通过工程文件、矢量图、实体模型和脚本与研究者现有的 CAD、CAE 及增材制造工作流协同使用，而不是替代这些软件。

![AHS 六手性点阵从中心线到实体，琥珀色标出中心圆环](assets/cover.png)

| 快速入口 | 直接访问 |
|---|---|
| **获取桌面版** | [使用资格、授权及获取方式](LICENSING.md) · [1.0 实机视频](https://www.bilibili.com/video/BV1ChUJzYEbs/) |
| **了解软件** | [38 种构型图鉴](docs/zh-CN/Library38.md) · [专题文档](#guides) · [Desktop 1.1.4 亮点](#desktop-highlights) |
| **科研资料** | [方法报告 v1.1.0](https://doi.org/10.5281/zenodo.25510373) · [全版本 DOI](https://doi.org/10.5281/zenodo.25383596) · [公开复核](docs/zh-CN/Verification.md) |
| **查看实际产物** | [A4 计算书](docs/zh-CN/Engineering-Reports.md) · [可编辑工程、SVG 与 DXF](examples/geometry-editor/README.md) · [更新记录](CHANGELOG.md) |

仓库提供图解指南、计算书样例和可运行的研究复核程序。Windows 桌面软件及工程源码[单独授权](LICENSING.md)。

## 面向力学超材料研究的三大工作台

![力学超材料工作流：参数化胞元、自定义结构、几何表征、制造交换及受支持的压缩建模](assets/diagrams/research-workflow-ZH.svg)

- **01 [Cell Studio · 胞元工作台](docs/zh-CN/Cell-Studio.md)**　选择经典构型、调整几何参数、构造有限阵列，准备受支持的压缩试件与压板装配。
- **02 [Simulation Studio · 仿真工作台](docs/zh-CN/Simulation-Studio.md)**　为受支持的试件配置 Abaqus/CAE 压缩建模及后处理脚本，也可独立读取 CSV 结果。
- **03 [Geometry Editor · 几何编辑器](docs/zh-CN/Geometry-Editor.md)**　编辑胞元肋形、构造梯度阵列及自定义平面结构。与胞元工作台一样，可进行几何表征与制造导出；自定义几何的仿真模型需在外部 CAE 中另行准备。

## Library38 · 38 种参数化胞元

[![Library38 八组构型，32 种平面与 6 种空间几何](assets/library.png)](docs/zh-CN/Library38.md)

**Library38 v2.7.1** 按几何特征分为八组，38 个编号下共有 60 套预设。点击上图看尺寸、复画依据和脚本支持范围。仅凭构型外观无法判定负泊松比。

以 [012 六手性蜂窝](docs/zh-CN/Library38.md#012) 为例，改变圆环半径，切点和周期距离会一起移动。下图采用半径 10 mm、半肋长 20 mm 的六手性构型，水平周期方向的切点位于圆心下方，用于说明切线和周期向量的关系。

[![012 六手性蜂窝的切点、切线倾角和周期向量](assets/diagrams/basis012.svg)](docs/zh-CN/Derivations.md)

## 几何表征与可复核计算书

**012 · 六手性蜂窝，论文预设。** 取圆环中心线半径 5 mm、半肋长 12.5 mm、肋厚 1.5 mm、拉伸深度 25 mm，水平周期方向的切点位于圆心上方。生成 3 × 3 有限阵列，边界选择半肋收口（half）。在物理属性窗口选择阵列，点选指标即可查看公式、输入数值及单位。

![Desktop 1.1.2 的 012 有限阵列精算结果](assets/views/properties012-ZH.png)

阵列有 **38 个孔**。以阵列的轴对齐包围盒为参考，材料占 **18.2668%**。以单个周期重复域为参考，材料占比为 **21.6179%**。参考域与边界收口不同，材料占比也不同。下方正方格算例展示这一差异。

![002 同一节距与壁厚下，孤立、周期和有限阵列的三种材料占比](assets/diagrams/square002.svg)

**002 · 节距 20 mm，壁厚 1 mm。** 孤立框为 80/441，周期窗口为 39/400，保留外壁的 2 × 2 阵列为 237/1681。分子和分母均为面积，单位 mm²。[逐步核算三种边界](docs/zh-CN/Physical-Properties.md)。

### 中英文 A4 计算书

[![012 详细计算书与 033 简明结果单的实际页面](assets/reports/preview-ZH.png)](docs/zh-CN/Engineering-Reports.md)

| [计算书样例](docs/zh-CN/Engineering-Reports.md) | English | 简体中文 |
|---|---|---|
| 012 · 六手性蜂窝 · 3 × 3 | [8 pages](examples/reports/012_Properties_EN.pdf) | [详细版 8 页](examples/reports/012_Properties_ZH.pdf) |
| 033 · 简单立方 · 单胞 | [2 pages](examples/reports/033_Summary_EN.pdf) | [摘要版 2 页](examples/reports/033_Summary_ZH.pdf) |

<a id="desktop-highlights"></a>

## Desktop 1.1.4 · 构造和表征梯度胞元结构

### Super Array 超级阵列 — 不必逐个重画胞元

[![直线、环形、二维阵列的肋厚梯度设计](assets/diagrams/super-array-ZH.svg)](docs/zh-CN/Geometry-Editor.md#super-array)

直线、环形阵列可以为每个重复胞元指定肋厚倍率。二维阵列（UV，以 U、V 两个平移向量定义排布方向）支持行列倍率相乘，也可逐项指定倍率矩阵。研究者可制备肋厚梯度不同、胞元中心线尺寸保持一致的试件设计，用于后续实验或仿真比较。直线及正交二维阵列支持依据实际材料截面投影自适应排布；相邻包络接触不代表材料已经连通。

### 独立调节肋厚，构造梯度试件

[![基础肋单元 2 mm，单肋倍率 1.5、胞元倍率 0.5/1/1.5、整体倍率 2，得到实际肋厚 3/6/9 mm](assets/diagrams/rib-hierarchy-ZH.svg)](docs/zh-CN/Geometry-Editor.md#rib-thickness)

每根基础肋单元都有独立的绝对肋厚与无量纲肋厚倍率；胞元组和阵列整体也可分别设置倍率。实际肋厚等于基础肋单元的绝对肋厚乘以自身及所属各层组的倍率。无需缩放骨架，就能控制单肋厚度、胞元之间的梯度和整体厚度，为力学性能对比研究提供可控的几何输入。

[![Desktop 1.1.4 · 选中梯度阵列整体后显示肋厚倍率和骨架包围盒捕捉点](assets/views/editor114/group-ZH.png)](examples/geometry-editor/README.md)

### 真实截面边界 — 度量材料，而不只是骨架

![V 形斜肋的骨架与实际材料边界对比：材料尖角随肋厚增大而外伸](assets/diagrams/section-boundary-ZH.svg)

轴对齐包围盒（AABB）可用于骨架定位与九点捕捉；截面 AABB 基于实际材料外边界，包含斜接尖角外伸。最小面积定向包围盒（OBB）与凸包提供不同的几何参考域，形心与惯性主轴描述材料分布。可根据研究目的比较面积、周长、填充率和截面惯性矩。[阅读几何定义](docs/zh-CN/Physical-Properties.md#section-envelopes)。

### 分析图接入 CAD 与科研排版

[![六个内凹胞元的截面分析：区分 AABB、OBB、凸包、各中心及主轴](assets/diagrams/graded-envelope-example-ZH.svg)](examples/geometry-editor/GE-114-section.svg)

| Desktop 1.1.4 实际样例 | 二次使用 |
|---|---|
| [可编辑的梯度 UV 工程](examples/geometry-editor/GE-114-super-array.auxjson) | 在几何编辑器打开，独立调整单根肋或胞元实例。 |
| [分析 SVG](examples/geometry-editor/GE-114-section.svg) | 矢量截面、选定分析线与可编辑标注，用于科研配图。 |
| [分析 DXF](examples/geometry-editor/GE-114-section.dxf) | 1:1 mm 世界坐标、闭合轮廓、有名图层和原生 POINT 中心点，交给 CAD 二次编辑。 |
| [算例说明和实机截图](examples/geometry-editor/README.md) | 实际产物、参数、几何读数与验证边界。 |

缩放、偏移和加工细化继续交由 CAD，割缝及刀路规划交由 CAM。分析 DXF 含辅助几何，**不能直接视为上机切割文件**。制造导出仍为独立入口。[查看格式说明](docs/zh-CN/Export-Formats.md#analysis-export)。

## 定制肋形与试件几何导出

在 [006 内凹六边形示例](docs/zh-CN/Geometry-Editor.md)中，将一对相对直肋替换为正弦曲线并匹配周期接缝，再构造 3 × 3 阵列。根据给定肋厚生成真实材料截面，并以指定深度拉伸为实体。

![006 同一阵列的骨架、成壁截面与拉伸实体](assets/makewall.png)

MakeWall 成壁功能统计整个画布的材料截面。「查看截面物理属性」还支持对选定结构临时调整肋厚、深度和密度，比较不同几何方案而不改变原工程。等待计算完成后即可读取结果。

![006 换肋截面的九个孔、形心和主轴](assets/diagrams/section006.svg)

壁厚 1.2 mm、深度 10 mm 时，一个区域内有九个孔。净面积 **780.450871 mm²**，内外轮廓总长 **1269.731092 mm**，尚未计入割缝补偿和空行程。形心位于 (25, 30) mm，较大主矩对应的轴角为 −52.20256°。拉伸体积 **7804.508709 mm³**。

[选择制造格式](docs/zh-CN/Export-Formats.md)　DXF 用于 CAD 线框与轮廓，SVG 用于矢量图，STEP 交换实体，STL 交给切片软件。制造几何与包含辅助分析线的分析图分别导出。[033 读回对比](docs/zh-CN/Verification.md)展示了网格分辨率对体积的影响。

## 在 Abaqus/CAE 中建立压缩模型

**005 · 双箭头，12 × 8。** 在 Cell Studio 中准备具有 12 列、8 行胞元的压缩试件。在 02 检查部件、[材料与截面](docs/zh-CN/Material-Library.md)、装配、分析步、相互作用、载荷和网格。60 套预设中有 49 套可生成 Abaqus/CAE 前处理建模脚本（Pre），另有 4 套理想铰与 7 套空间杆系需另行建模。

![005 试件在 Simulation Studio 1.1.2 中的材料配置](assets/views/simulation005-ZH.png)

**历史实机记录 · AHS 1.0 流程，Abaqus/CAE 2026。** 试件 135,360 个单元，两块压板各 612 个，共 **136,584** 个。该记录止于模型创建和保存。数据检查、作业提交与响应验证仍需另行完成。Abaqus 需单独授权。

![005 在 Abaqus/CAE 2026 中的建模保存记录](assets/views/cae.png)

**独立示例 · 2 × 2 合成数据。** [练习读入 CSV](docs/zh-CN/Simulation-Studio.md)，核对力的符号和功。示例曲线使用合成数据，不能用于评价上方 12 × 8 模型的响应。

## AI for Science · 可复核的几何研究

AHS 以确定性参数化几何算法为基础，日常运行无需大模型。[AI 辅助研究示例](docs/zh-CN/AI-assisted-Development.md)展示如何检查双箭头胞元的节距变化和三手性胞元的切点关系。研究者也可利用公开坐标与公式独立复算，不必获得桌面源码。

<a id="guides"></a>

## 文档与样例

| 任务 | 专题 |
|---|---|
| 构造 | [构型图鉴](docs/zh-CN/Library38.md) · [几何推导](docs/zh-CN/Derivations.md) · [胞元工作台](docs/zh-CN/Cell-Studio.md) |
| 度量 | [物理属性](docs/zh-CN/Physical-Properties.md) · [计算书](docs/zh-CN/Engineering-Reports.md) |
| 制造 | [几何编辑器](docs/zh-CN/Geometry-Editor.md) · [制造交换](docs/zh-CN/Export-Formats.md) |
| 仿真 | [仿真工作台](docs/zh-CN/Simulation-Studio.md) · [材料库](docs/zh-CN/Material-Library.md) |
| 复核 | [公开验证](docs/zh-CN/Verification.md) · [AI 辅助开发](docs/zh-CN/AI-assisted-Development.md) · [常见问题](docs/zh-CN/FAQ.md) |

## 运行研究复核

[公开复核包 1.1.0](verification/README.md) 含 [120 条记录](verification/inputs/matrix.csv)，覆盖 38 种构型、60 套预设，每套都有单胞与阵列。仓库根目录执行以下命令即可离线跑 **36 项测试**，仅需 Python 3.10 及以上版本的标准库。

~~~shell
cd verification
python check.py
python section_check.py
python -m unittest discover -v
~~~

[查看十项几何核验的内容与证据边界（V1–V10）](docs/zh-CN/Verification.md)。下方 DOI 对应正式发布的 1.1.0 方法报告。

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. [Methods report v1.1.0](https://doi.org/10.5281/zenodo.25510373) · [CITATION.cff](CITATION.cff)

## 获取与联系

[授权对照与购买入口](LICENSING.md) · [知乎技术文章与组织名录](https://zhuanlan.zhihu.com/p/2118304742870995180) · [哔哩哔哩 1.0 实录](https://www.bilibili.com/video/BV1ChUJzYEbs/) · [更新记录](CHANGELOG.md)

桌面版两档许可均限学习、教学演示与非商业科研。订购前请核对第三方使用条件。[四份公开复核与测试脚本](verification/LICENSE-MIT.txt)采用 MIT，原创指南、图件和数据采用 CC BY 4.0，第三方内容仍按各自条款使用。

[Genrong Xu](https://github.com/know634) · [ORCID 0009-0001-5149-4499](https://orcid.org/0009-0001-5149-4499) · [know634@foxmail.com](mailto:know634@foxmail.com)
