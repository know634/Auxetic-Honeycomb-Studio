# Auxetic Honeycomb Studio

[English](README.md) · **Desktop 1.1.2** · Windows x64 · [文档](#guides) · [研究报告](https://doi.org/10.5281/zenodo.25383596) · [公开复核](docs/zh-CN/Verification.md) · [获取桌面版](LICENSING.md) · [实机视频](https://www.bilibili.com/video/BV1ChUJzYEbs/)

从参数化胞元出发，量截面、做阵列、导出 3D 打印实体，或为受支持的试件生成 Abaqus/CAE 建模脚本。

![AHS 六手性点阵从中心线到实体，琥珀色标出中心圆环](assets/cover.png)

**快速上手**　[看 38 种构型](docs/zh-CN/Library38.md) · [读一份详细计算书](examples/reports/012_Properties_ZH.pdf) · [运行公开复核](docs/zh-CN/Verification.md)

仓库提供图解指南、计算书样例和可运行的研究复核程序。Windows 桌面软件及工程源码[单独授权](LICENSING.md)。

## 从哪里开始

![01 可送受支持试件到 02。01 与 03 均可表征和制造导出，02 也可独立读取 CSV。](assets/diagrams/workflow.svg)

- **01 [Cell Studio](docs/zh-CN/Cell-Studio.md)**　调整胞元参数，检查有限阵列。把支持的试件与压板一起送入 02。
- **02 [Simulation Studio](docs/zh-CN/Simulation-Studio.md)**　配置压缩模型，也可单独读入结果 CSV。
- **03 [Geometry Editor](docs/zh-CN/Geometry-Editor.md)**　自由替边、绘制平面零件。01 与 03 都可测量和制造导出。03 的自定义几何需另行准备仿真模型。

## Library38 · 从一个切点到一件试样

[![Library38 八组构型，32 种平面与 6 种空间几何](assets/library.png)](docs/zh-CN/Library38.md)

**Library38 v2.7.1** 按几何特征分为八组，38 个编号下共有 60 套预设。点击上图看尺寸、复画依据和脚本支持范围。仅凭构型外观无法判定负泊松比。

以 [012 六手性蜂窝](docs/zh-CN/Library38.md#012) 为例，改变圆环半径，切点和周期距离会一起移动。旧例 S1 的半径为 10 mm，半肋长 20 mm，水平首切点在下方。封面另取六边形范围，用整肋展示连接关系。

[![012 旧例的下方切点、切线倾角和周期向量](assets/diagrams/basis012.svg)](docs/zh-CN/Derivations.md)

## 查看物理属性，带走计算过程

**012 · 论文预设**　这次水平首切点在上方。取半径 r = 5、半肋 ℓ = 12.5、壁厚 t = 1.5、深度 d = 25 mm，生成 3 × 3 阵列，边界选 half。打开物理属性，从当前胞元切到阵列，点选指标查看公式、数值代入和单位。

![Desktop 1.1.2 的 012 有限阵列精算结果](assets/views/properties012-ZH.png)

阵列有 **38 个孔**。以阵列的轴对齐包围盒为参考，材料占 **18.2668%**。换到周期域，得到 **21.6179%**。差异从何而来？换一个能逐条数清共壁的正方格就容易理解了。

![002 同一节距与壁厚下，孤立、周期和有限阵列的三种材料占比](assets/diagrams/square002.svg)

**002 · 节距 20 mm，壁厚 1 mm。** 孤立框为 80/441，周期窗口为 39/400，保留外壁的 2 × 2 阵列为 237/1681。分子和分母均为面积，单位 mm²。[逐步核算三种边界](docs/zh-CN/Physical-Properties.md)。

### 中英文 A4 计算书

[![012 详细计算书与 033 简明结果单的实际页面](assets/reports/preview-ZH.png)](docs/zh-CN/Engineering-Reports.md)

| [计算书样例](docs/zh-CN/Engineering-Reports.md) | English | 简体中文 |
|---|---|---|
| 012 · 六手性蜂窝 · 3 × 3 | [8 pages](examples/reports/012_Properties_EN.pdf) | [详细版 8 页](examples/reports/012_Properties_ZH.pdf) |
| 033 · 简单立方 · 单胞 | [2 pages](examples/reports/033_Summary_EN.pdf) | [摘要版 2 页](examples/reports/033_Summary_ZH.pdf) |

## 换一条肋，再成壁

在 [006 换肋示例](docs/zh-CN/Geometry-Editor.md)中，用一段正弦波替换直线，配好对边，再排成 3 × 3。选中骨架即可读长度和框尺寸。要真正绘制边界，可生成 AABB、OBB 或凸包线组。新线组也会参与成壁。

![006 同一阵列的骨架、成壁截面与拉伸实体](assets/makewall.png)

MakeWall 摘要统计全图。属性弹窗可以单独取出选区，临时调整壁厚、深度和密度。试算不回写，等更新提示消失后再读新值。

![006 换肋截面的九个孔、形心和主轴](assets/diagrams/section006.svg)

壁厚 1.2 mm、深度 10 mm 时，一个区域内有九个孔。净面积 **780.450871 mm²**，内外轮廓总长 **1269.731092 mm**，尚未计入割缝补偿和空行程。形心位于 (25, 30) mm，较大主矩对应的轴角为 −52.20256°。拉伸体积 **7804.508709 mm³**。

[选择制造格式](docs/zh-CN/Export-Formats.md)　DXF 用于 CAD 线框与轮廓，SVG 用于矢量图，STEP 交换实体，STL 交给切片软件。[033 读回对比](docs/zh-CN/Verification.md)展示了网格分辨率对体积的影响。

## 在 Abaqus/CAE 中建立压缩模型

**005 · 双箭头，12 × 8。** 回到 Cell Studio 制备受支持的试件。在 02 检查部件、[材料与截面](docs/zh-CN/Material-Library.md)、装配、分析步、相互作用、载荷和网格。60 套预设中有 49 套可生成候选 Pre 脚本，另有 4 套理想铰与 7 套空间杆系需另行建模。

![005 试件在 Simulation Studio 1.1.2 中的材料配置](assets/views/simulation005-ZH.png)

**历史实机记录 · AHS 1.0 流程，Abaqus/CAE 2026。** 试件 135,360 个单元，两块压板各 612 个，共 **136,584** 个。该记录止于模型创建和保存。数据检查、作业提交与响应验证仍需另行完成。Abaqus 需单独授权。

![005 在 Abaqus/CAE 2026 中的建模保存记录](assets/views/cae.png)

**独立示例 · 2 × 2 合成数据。** [练习读入 CSV](docs/zh-CN/Simulation-Studio.md)，核对力的符号和功。示例曲线使用合成数据，不能用于评价上方 12 × 8 模型的响应。

## AI for Science

让助手画一个双箭头，怎样知道坐标来自算法？[用 005 和 010 做一次实验](docs/zh-CN/AI-assisted-Development.md)，在授权范围内调用项目构造函数，检查水平节距和圆弧切点。日常使用无需接入大模型。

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

[V1–V10 的验证范围](docs/zh-CN/Verification.md)　归档 README 保留发布前的引用提示，引用本次修订请使用下方正式 DOI。

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. [Methods report v1.1.0](https://doi.org/10.5281/zenodo.25510373) · [CITATION.cff](CITATION.cff)

## 获取与联系

[授权对照与购买入口](LICENSING.md) · [知乎技术文章与组织名录](https://zhuanlan.zhihu.com/p/2118304742870995180) · [哔哩哔哩 1.0 实录](https://www.bilibili.com/video/BV1ChUJzYEbs/) · [更新记录](CHANGELOG.md)

桌面版两档许可均限学习、教学演示与非商业科研。订购前请核对第三方使用条件。[四份公开复核与测试脚本](verification/LICENSE-MIT.txt)采用 MIT，原创指南、图件和数据采用 CC BY 4.0，第三方内容仍按各自条款使用。

[Genrong Xu](https://github.com/know634) · [ORCID 0009-0001-5149-4499](https://orcid.org/0009-0001-5149-4499) · [know634@foxmail.com](mailto:know634@foxmail.com)
