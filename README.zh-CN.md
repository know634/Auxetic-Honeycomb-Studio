# Auxetic Honeycomb Studio｜几何复核

[English](README.md) · 方法报告 1.0.0 · Genrong Xu

**AHS Desktop 1.0.0 研究配套资料** · [在 Zenodo 阅读报告](https://doi.org/10.5281/zenodo.25383597)

本仓库提供几何复核脚本和参考数据。AHS 桌面软件单独授权，未随仓库分发。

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

## 引用

Genrong Xu (2026). *Auxetic Honeycomb Studio: An Integrated Framework for Parametric Design, Geometric Verification, and Computational Modeling of Cellular Structures*. Methods report, version 1.0.0. [https://doi.org/10.5281/zenodo.25383597](https://doi.org/10.5281/zenodo.25383597)

[引用文件](CITATION.cff) · [作者主页](https://github.com/know634) · [know634@foxmail.com](mailto:know634@foxmail.com)

## 授权范围

两份 Python 脚本采用 [MIT 许可](verification/LICENSE-MIT.txt)。原创文档、图件和数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。第三方材料遵循各自的条款。
