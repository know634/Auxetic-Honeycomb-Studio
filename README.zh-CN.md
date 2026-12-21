# Auxetic Honeycomb Studio

[English](README.md) · **桌面版 1.0.1** · Windows x64 · [38 种胞元](docs/zh-CN/Library38.md) · [方法报告](https://doi.org/10.5281/zenodo.25383597) · [桌面版授权](LICENSING.md)

**从胞元设计到 3D 打印与有限元仿真。**

![AHS Desktop · 012 六手性阵列与高亮重复单元](assets/cover.png)

改圆环半径、换肋的形状，不用从头重画整片蜂窝。AHS 桌面版可以把胞元排成阵列，加厚并生成实体，交给切片软件。做压缩研究时，还能把受支持的试件和压板一起带入 Abaqus 建模流程。

本仓库公开产品图解和可运行的研究复核资料。Windows 桌面程序及工程源码单独授权，详见[个人与组织许可对照](LICENSING.md)。

- **3D 打印**　从[构型库](docs/zh-CN/Cell-Studio.md)选型，或在[几何画布](docs/zh-CN/Geometry-Editor.md)自由设计。画布上用 MakeWall 加厚成形，再[导出 STL 或 STEP](docs/zh-CN/Export-Formats.md)。这条路线无需安装 Abaqus。
- **有限元仿真**　从 Cell Studio 把受支持的试件送入 [Simulation Studio](docs/zh-CN/Simulation-Studio.md)，确认材料、接触、载荷和网格后，生成 Abaqus/CAE 建模脚本。

## 做完能带走什么？

| 任务 | 可以复用的工作 | 交付物 |
|---|---|---|
| 换一组尺寸 | 胞元构造规则、绘制步骤和周期向量 | 可继续编辑的 `.auxjson` 工程 |
| 准备加工几何 | 阵列、加厚、拉伸 | DXF / SVG 轮廓、STEP 实体或 STL 网格 |
| 配置压缩算例 | 沿用受支持的试件，逐项确认七个模块 | Abaqus/CAE Python 脚本 |
| 整理结果 | 读取配套历史数据或独立 XY 点列 | CSV 工作流、图件和 PDF |

## 先选一个接近目标的构型

[![Library38 · eight groups, IDs 001–038](assets/library.png)](docs/zh-CN/Library38.md)

**38 个构型 · 8 组 · 60 套预设。** 可以拿方格做对照，比较不同手性连接，也可以查看空间桁架。点开[逐项图鉴](docs/zh-CN/Library38.md)，能按编号查单图、参数、来源和脚本支持范围。编号描述几何，力学表现还取决于试件与加载条件。

## Cell Studio · 六根肋的切点怎么跟着圆环走？

**012 / 六手性** · 中心线半径 10 mm，半肋长 20 mm，整肋长 40 mm，两环中心距 44.72136 mm。保持肋长，把半径调到 15 mm，中心距就变成 50 mm。即使阵列行列数相同，试件外廓也会改变。

![012 · Cell Studio](assets/views/s1.png)

[在 Cell Studio 中制备试件](docs/zh-CN/Cell-Studio.md) · [查看切点、角度和周期推导](docs/zh-CN/Derivations.md)

## Geometry Editor · 只换一条边，保留其余构造

**006 / 内凹六边形** · 在 Geometry Editor 中选一条直肋，保留两端，试画圆弧、抛物线、悬链线或正弦曲线。下图从一条边开始，对两条周期配对边都应用振幅 2 mm 的波形，再复制胞元。

![006 · 原始直边、上下配对波形与九个副本](assets/wave.png)

## MakeWall · 从草图到 3D 打印

同一套阵列想试两种壁厚？保留中心线草图，改壁厚后再点一次 **MakeWall**。AHS 会为整套阵列生成墙体截面，省去逐根偏移、修剪和处理交接处的重复操作。

![006 几何示意图，依次展示阵列骨架、带九个孔的加厚截面与拉伸实体](assets/makewall.png)

*根据桌面版 006 示例绘制。阵列为 3 × 3，壁厚 1.2 mm，拉伸深度 10 mm。*

1. **看截面。** 本例得到 1 个连通材料区、9 个孔。改变壁厚后，重点检查最窄的开口和肋的连接处。
2. **选格式。** 交给切片软件用 **STL**，继续在 CAD 里加工用 **STEP**，只需要二维轮廓可选 **DXF** 或 **SVG**。
3. **预览切片。** 按毫米导入 STL，核对外形尺寸，再结合打印机和材料逐层检查薄壁走线与间隙。

保存可编辑工程，下一轮可以直接改壁厚。画布自定义几何走独立制造流程，不直接送入压缩模块。

[跟着界面完成替边](docs/zh-CN/Geometry-Editor.md) · [选择 DXF、SVG、STEP 或 STL](docs/zh-CN/Export-Formats.md)

## Simulation Studio · 把压缩试件带到 Abaqus/CAE

**005 / 双箭头** · 这是另一套从 Cell Studio 开始的案例。12 × 8 试件和压板一起进入 Simulation Studio。选择材料卡，检查加载方向和网格设置，再导出 Python 脚本。

![005 · AHS material card and prepared 12 × 8 specimen](assets/views/property.png)

在 Abaqus/CAE 2026 中运行脚本，示例保存的模型含 **135,360 个试件单元**，每块压板 **612 个单元**。提交作业前可以在 CAE 内查看装配、检查并修改模型。

![005 · generated model in Abaqus/CAE 2026](assets/views/cae.png)

**60 套预设中有 49 套支持生成脚本**。上图记录到建模保存。自行完成求解后，用配套 Post 脚本提取 CSV，绘制力与位移曲线、检查能量并导出 PDF。指南另用 **2 × 2 合成数据**演示读图。

[七个建模模块与结果页](docs/zh-CN/Simulation-Studio.md) · [查阅七组钛合金分位表](docs/zh-CN/Material-Library.md)

## 获取桌面版

[授权对照与获取方式](LICENSING.md) · [知乎实机演示与组织名录](https://zhuanlan.zhihu.com/p/2118304742870995180)

[know634@foxmail.com](mailto:know634@foxmail.com) · [安装、兼容性与授权 FAQ](docs/zh-CN/FAQ.md)

Windows x64 发行包请解压到长期使用的目录。首次联网初始化，以后本地启动。移动目录或重命名上级目录后，请重新解压到空目录并初始化。建模脚本需另备 Abaqus/CAE 2026。设计几何、导出零件和读取 CSV 可独立使用。

## 研究复核

[阅读方法报告](https://doi.org/10.5281/zenodo.25383597) · [复核资料](verification/README.md) · Python 3.10+ · 19 项测试

<details>
<summary>端点重合，共边为何还能差 2 mm？展开查看反例和 V1–V4 复算命令。</summary>

**Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures**

把蜂窝的一条直肋换成完整正弦波。两端的位置没有变，中点也仍然落在原来的直线上。如果相邻胞元保留了原来的直肋，两侧还会共边吗？

![左图显示沿归一化弧长的接缝偏差，右图单独考察离散精度。](figures/seam.png)

本例弦长 30 mm、振幅 2 mm。在各自弧长的四分之一和四分之三处，两条边都相差 **2.000 mm**。将两侧换成匹配的正弦曲线，三档采样下的误差都接近浮点舍入量。右图将折线与 8,192 段参考曲线比较，说明共边吻合程度和曲线离散精度需要分别检查。

## 本地复算

在本目录打开终端，使用 Python 3.10 或以上版本。仅用标准库。

~~~shell
cd verification
python check.py
python -m unittest -v test_checks
~~~

脚本读取固定坐标，在终端输出 JSON。必要检查失败时返回非零退出码。加 `--save` 会替换 `results/check.json`。请按 `inputs/plan.json` 的容差比较，极小的浮点误差和峰值位置可能随平台变化。

| 项目 | 可独立复算的内容 |
|---|---|
| V1 | 从半径和半肋长计算六手性切点、方位和周期 |
| V2 | 核对六条路径的端点、圆弧半径及两组正弦曲线内部坐标 |
| V3 | 对齐三对公共边，按归一化弧长取样，加入保留直肋的失配对照 |
| V4 | 核对阵列变换和截面记录。重新生成壁厚并集需要编辑器 |

![两个圆环的内公切线及半肋长构造。](figures/hexachiral.png)

图中半径 10 mm、半肋长 20 mm，圆心距为 44.721360 mm。界面给出的构造角与直肋方位角使用不同的参考方向。

## 资料范围

[复核说明](verification/README.md)列出单位、判据和结果字段。[构型索引](verification/results/catalogue.csv)收录八组 38 项的首个预设及出处。构型编号本身不能说明实测泊松比。

桌面程序、内部回归库和 Abaqus 需另行取得。本文 12 × 8 案例的实机记录截至模型保存，另一个 2 × 2 后处理示例使用合成数据。两者均不能证明压缩响应已经通过物理验证。

</details>

## 引用

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. Methods report, version 1.0.0. [https://doi.org/10.5281/zenodo.25383597](https://doi.org/10.5281/zenodo.25383597)

[引用文件](CITATION.cff) · [作者主页](https://github.com/know634) · [ORCID: 0009-0001-5149-4499](https://orcid.org/0009-0001-5149-4499) · [know634@foxmail.com](mailto:know634@foxmail.com)

## 授权范围

两份 Python 脚本采用 [MIT 许可](verification/LICENSE-MIT.txt)。原创文档、图件和数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。第三方材料遵循各自的条款。

[授权说明](LICENSING.md) · [更新记录](CHANGELOG.md)
