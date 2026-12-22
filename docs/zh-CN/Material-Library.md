[AHS 桌面版](../../README.zh-CN.md) · [English](../en/Material-Library.md) · [FAQ](FAQ.md)

# 材料库 · 一种合金的七组分位表

[FDA 资料](https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/additively-manufactured-titanium-6-aluminum-4-vanadium-material-models)与[手册第 5 页](https://origin-cdrh-rst.fda.gov/sites/default/files/2026-08/User%20Manual_Additively%20Manufactured%20Titanium%20%E2%80%93%206%20Aluminum%20%E2%80%93%204%20Vanadium%20Material%20Models.pdf#page=5)给出增材制造、Z 向成形并经热等静压处理的 Ti-6Al-4V ELI 准静态单调拉伸数据。每一分位对应自己的弹性模量和 15 对真应力与等效塑性应变。下表摘录首个屈服点和颈缩参考值。

| 分位 | E (MPa) | ν | 首屈服 (MPa) | 颈缩塑性应变 | 颈缩应力 (MPa) |
|---|---:|---:|---:|---:|---:|
| P1 | 117885 | 0.36 | 816.7 | 0.0208 | 932.1 |
| P15.9 | 124514 | 0.36 | 879.9 | 0.0306 | 1022.7 |
| P25 | 127547 | 0.36 | 922.8 | 0.0329 | 1045.9 |
| P50 | 131436 | 0.36 | 977.6 | 0.0392 | 1094.7 |
| P75 | 134657 | 0.36 | 1001.6 | 0.0447 | 1124.2 |
| P84.1 | 137061 | 0.36 | 1012.2 | 0.0492 | 1147.9 |
| P99 | 137683 | 0.36 | 1054.2 | 0.0604 | 1223.1 |

下图为 Desktop 1.0 存档材料卡。

![P50 分位材料卡](../../assets/views/card.png)

**P50** · E = 131.436 GPa = 131436 MPa，ν = 0.36。先填应力，再填塑性应变，首行为 `977.6, 0.0000`。示例另取 [3D Systems 第 2 页](https://www.3dsystems.com/sites/default/files/2018-03/3d-systems-laserform-ti-gr23%28a%29-datasheet-us-a4-2018.03.21-web.pdf#page=2)的理论密度，4420 kg/m³ × 10⁻¹² = 4.42 × 10⁻⁹ tonne/mm³。该密度并非 FDA 试样实测值。

在[属性模块](Simulation-Studio.md)复制到自定义，填实测密度并记录出处。塑性应变从零开始严格递增。留空为纯弹性，单点为理想塑性。写入前检查软化段和单位。

颈缩后硬化为模型描述，材料卡未给断裂准则。压缩、循环、卸载、温度及应变率效应须另行验证。输入的 ν 属于合金，研究点阵等效响应需测量横向和轴向变形。

[估算质量](Physical-Properties.md)时输入致密基体密度。表观密度已经计入孔隙，用它乘净实体体积会重复扣除孔隙。另行核对[仿真单位](Simulation-Studio.md)。
