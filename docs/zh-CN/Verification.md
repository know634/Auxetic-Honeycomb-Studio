[AHS 桌面版](../../README.zh-CN.md) · [English](../en/Verification.md) · [FAQ](FAQ.md)

# 复算几何结果

[方法报告 1.1.0](https://doi.org/10.5281/zenodo.25510373) · [所有版本](https://doi.org/10.5281/zenodo.25383596) · [引用信息](../../CITATION.cff)

[归档复核包](../../verification/README.md)保留原引用提示及[原始摘要清单](../../verification/SHA256SUMS)。归档目录内 README 的当前 SHA-256 与原始清单不一致；其余 18 项此前核对一致。为保留归档出处，README 与清单均未经改写。引用正式发布的研究配套 1.1.0，请使用 **10.5281/zenodo.25510373**。扩展算例的桌面端记录来自 1.1.2。

## 在仓库根目录运行

Python 3.10 及以上 · 仅标准库 · 可离线运行 · 36 项测试

~~~shell
cd verification
python check.py
python section_check.py
python -m unittest discover -v
~~~

两份 JSON 输出分别对照 [check.json](../../verification/results/check.json) 和 [extension.json](../../verification/results/extension.json)。第一次可核对 `V7_006.area` 是否约为 780.450871 mm²，再把 `outer` 与 `inner` 相加。测试也会在内存中构造错误输入，检查能否拒绝异常。

| 编号 | 可复算内容与证据边界 |
|---|---|
| V1 | 用向量重构 012 的切线并对照切点。整肋长为存储半肋长的两倍。 |
| V2 | 校验替换边的端点和部分内部采样。完整正弦波与直肋可有相同端点。 |
| V3 | 将下边反向并平移 (0, 20) mm，按等弧长比例比较接缝。 |
| V4 | 核对记录的拓扑并积分 [006 环坐标](../../verification/inputs/section006.json)。保留旧字段 `V4_record_check_only`。未独立重建成壁布尔并集。 |
| V5 | 与历史 HTML 构造图鉴的几何对照记录；原始比较程序不包含在公开复核包中。 |
| V6 | 历史 005 脚本准备及另行记录的 CAE 模型保存。未复现求解。 |
| V7 | 对 006 和 [012](../../verification/inputs/chiral012.json) 的环积分，用简单解析几何和逐级加密的多边形圆环对照。 |
| V8 | 用正方格解析关系对照 002 周期窗口与有限阵列。 |
| V9 | 对 006 轮廓施加刚体变换，核对形心移动与主矩不变性。 |
| V10 | 按[交换记录](../../verification/inputs/exchanges.json)复算差异。重新导出和读回需相应软件。 |

[扩展容差](../../verification/inputs/plan110.json)在规定的比较中取绝对下限与相对项的较大值。面积与二次矩下限分别为 10⁻⁸ mm²、10⁻⁶ mm⁴，对应相对项系数为 10⁻¹⁰。复算用存储精度。早期记录见[原计划](../../verification/inputs/plan.json)。

## 60 对记录，共 120 行

[矩阵](../../verification/inputs/matrix.csv)覆盖 38 个构型编号。每套预设包含单胞和有限阵列，53 套平面预设取 2 × 2，7 套空间预设取 2 × 2 × 2。用 `material_raw` 除以 `domain_raw` 得材料占比。有限值有 52 对较低、7 对较高、1 对相同。统计取决于预设和边界。几何数据的一致性不能验证实际力学响应。

## 033 · 网格加密改变了什么？

![简单立方骨架、网格投影和相对 STEP 的体积差](../../assets/diagrams/cubic033.svg)

对 [864 个三角面](../../verification/inputs/cubic033.json)积分得 357.4168 mm³，STEP 读回为 361.5194 mm³。对[各档网格](../../verification/inputs/refine033.json)，将体积差除以 STEP 体积。q 从 12 增至 96，差异由约 4.49% 降至 0.071%。这一趋势仅适用于本例的杆系与曲面表达。

[物理属性](Physical-Properties.md) · [计算书样例](Engineering-Reports.md) · [制造交换](Export-Formats.md)
