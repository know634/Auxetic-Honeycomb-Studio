[AHS 桌面版](../../README.zh-CN.md) · [English](../en/FAQ.md) · [FAQ](FAQ.md)

# FAQ

### 如何获取桌面版？

先看[使用资格、购买入口和老订单核验](../../LICENSING.md)。两档均限学习、教学演示与非商业科研。即使不用 STEP，也要在订购和初始化前核对 CasADi / METIS 4.0 条件。GitHub 提供公开配套资料。

### Windows x64 如何启动？

将桌面发行包解压至长期使用的空目录。首次联网运行 `01_Initialize_China.bat` 或 `01_Initialize_Global.bat`，二选一。看到 Ready 后用 `02_Launch.bat` 离线启动。上级目录改名导致运行环境报移动时，另存工程，从原发行包重新解压至新空目录并初始化。

### 必须安装 Abaqus 吗？

仅 Abaqus 流程需要。前处理建模脚本（Pre）和后处理脚本（Post）在另行取得的 Abaqus/CAE 2026 中运行。[设计](Cell-Studio.md)、[导出](Export-Formats.md)和 CSV 绘图可独立使用。

### 自定义曲线可以直接生成压缩仿真脚本吗？

[几何编辑器](Geometry-Editor.md)可编辑 32 个平面构型及自绘几何并导出；自定义几何的压缩模型需要在外部 CAE 软件中另行准备。[仿真工作台](Simulation-Studio.md)仅接收胞元工作台中受支持的试件。可查[支持的 49 套预设](Library38.md)与[材料出处](Material-Library.md)。

### 没有桌面版如何复算？

在仓库根目录用 Python 3.10 及以上版本执行以下命令，仅需标准库。

~~~shell
cd verification
python check.py
python section_check.py
python -m unittest discover -v
~~~

[36 项测试](Verification.md)使用标准库，包含存档轮廓的净面积复算，不运行求解器。

### 为什么 PDF 按钮是灰色的？

改动参数会触发试算。橙色更新提示出现时，表格可能仍是上次的结果。请等待精算完成并检查警告。无需安装也能查看[计算书样例](Engineering-Reports.md)。
