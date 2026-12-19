[AHS 桌面版](../../README.zh-CN.md) · [English](../en/FAQ.md) · [FAQ](FAQ.md)

# FAQ

### 如何获取桌面版？

[邮件联系 Genrong Xu](mailto:know634@foxmail.com)，附用途与目标格式。GitHub 压缩包提供指南和研究资料。[授权说明](../../LICENSING.md)区分商业应用、脚本与文档。

### Windows x64 如何启动？

将桌面发行包解压至长期使用的空目录。首次联网运行 `01_Initialize_China.bat` 或 `01_Initialize_Global.bat`，二选一。看到 Ready 后用 `02_Launch.bat` 离线启动。上级目录改名导致运行环境报移动时，另存工程，从原发行包重新解压至新空目录并初始化。

### 必须安装 Abaqus 吗？

仅 Abaqus 流程需要。Pre 和 Post 在另行取得的 Abaqus/CAE 2026 中运行。[设计](Cell-Studio.md)、[导出](Export-Formats.md)和 CSV 绘图可独立使用。

### 自定义曲线能送去压缩吗？

[03](Geometry-Editor.md) 可编辑 32 个平面构型及自绘几何并导出。[02](Simulation-Studio.md) 接收 01 的受支持快照。可查[支持的 49 套预设](Library38.md)与[材料出处](Material-Library.md)。

### 没有桌面版如何复算？

在仓库根目录用 Python 3.10 及以上版本执行以下命令，仅需标准库。

~~~shell
cd verification
python check.py
python -m unittest -v test_checks
~~~

对照[推导](Derivations.md)与[记录说明](../../verification/README.md)。检查范围包括几何和已记录的截面计数，不运行求解器。
