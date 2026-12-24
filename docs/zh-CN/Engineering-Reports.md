[AHS 桌面版](../../README.zh-CN.md) · [English](../en/Engineering-Reports.md) · [FAQ](FAQ.md)

# 如何核对一份计算书

![012 和 033 桌面版计算书原页预览](../../assets/reports/preview-ZH.png)

以下 A4 样例由 Desktop 1.1.2 在精算完成后直接导出。无需安装即可阅读。

| 样例范围 | English | 简体中文 |
|---|---|---|
| 012 · 3 × 3 · 8 页 | [Calculations](../../examples/reports/012_Properties_EN.pdf) | [详细计算书](../../examples/reports/012_Properties_ZH.pdf) |
| 033 · 单胞 · 2 页 | [Summary](../../examples/reports/033_Summary_EN.pdf) | [简明结果单](../../examples/reports/033_Summary_ZH.pdf) |

## 012 · 先核对计算范围

![012 有限阵列的属性、单位与主矩推导](../../assets/views/properties012-ZH.png)

在 [Cell Studio](Cell-Studio.md) 选择论文预设（paper）、半肋收口（half）与 3 × 3 阵列。中心线半径 5 mm，半肋 12.5 mm，壁厚 1.5 mm，深度 25 mm，水平周期方向的切点位于圆心上方。属性窗口选当前阵列。点选指标查看公式与代入过程，核对预览和最终值后导出详细计算书。

阵列有 38 个孔，净面积 2443.176146 mm²，除以阵列轴对齐包围盒（AABB）面积得 18.2668%。周期域内材料为 135.732008 mm²，参考面积 627.868418 mm²，占比 21.6179%。孤立胞元的 147.650442 mm² 不能直接代入周期分子。

## 033 · 核对空间体积

![033 空间体积和有向四面体求和](../../assets/views/properties033-ZH.png)

选择图册预设，边长 20 mm，杆径 1.4 mm。选当前胞元和简明结果单。用[网格复算和 V10](Verification.md)核对孤立体积 357.416791 mm³。未指定切面时，空间结果单不提供平面截面量。

做[画板试算](Geometry-Editor.md)时，请随项目记录选区、临时参数、单位及参考域。试算不修改原工程。等打印和 PDF 按钮可用，再检查警告信息。参阅[公式与单位](Physical-Properties.md)。
