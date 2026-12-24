# Desktop 1.1.4 · Public documentation and example provenance

[English home](../README.md) · [中文首页](../README.zh-CN.md) · [Changelog / 更新记录](../CHANGELOG.md)

## Research materials / 研究资料

The public repository describes AHS as dedicated software for mechanical metamaterials research, complementing existing CAD, CAE and manufacturing tools. It includes bilingual guides, explanatory vector diagrams, actual Desktop example outputs and public research verification. The Windows Desktop application and engineering source are licensed separately.

公开仓库围绕力学超材料研究提供双语指南、科研示意图、桌面版实际产物和公开复核资料。AHS 与既有 CAD、CAE 和制造软件协同使用；Windows 桌面程序及工程源码需单独授权。

- Desktop 1.1.4 · Library38 2.7.1 · [Research companion 1.1.0 / 研究复核配套](../verification/README.md)
- [Graded cellular specimen, actual editable project and analysis drawings / 梯度胞元试件、实际工程及分析图](../examples/geometry-editor/README.md)
- [Geometric verification and evidence limits / 几何复核内容及证据边界](en/Verification.md) · [中文](zh-CN/Verification.md)

## Figures and evidence / 图件与证据

Five explanatory diagrams have English and Chinese editions. The array and rib-thickness diagrams illustrate mathematical design relationships; the graded-specimen analysis diagram is composed from the original exported SVG geometry. They can be regenerated offline with Python 3.10 or newer using `python tools/draw_readme_diagrams.py`; this script is for explanatory graphics, not a substitute for Desktop geometry construction.

五组说明图件提供中英文版本。阵列和肋厚图解释可控几何变量与数学关系；梯度试件截面分析图采用原始 SVG 导出的实际几何。图件可通过 Python 3.10 及以上离线重新生成，不含桌面版几何构造能力。

The sample DXF was previously checked for R2018 format, millimetre units, 12 closed section loops, independent analysis layers and three native centre POINT entities. Independent contour integration gave a material area of 500.000000509 mm², convex hull area of 4405.722729223 mm² and hull perimeter of 267.586871632 mm. The original vector files and project are retained unchanged.

示例 DXF 已有格式、单位、12 条闭合截面轮廓、独立分析图层及三个原生中心点实体的核验记录。独立轮廓积分得到材料净面积 500.000000509 mm²、凸包面积 4405.722729223 mm² 和凸包周长 267.586871632 mm。原始工程及导出文件保持原样。

The refreshed Desktop 1.1.4 editor screenshots show the updated rib-thickness controls and array equation displays. Other versioned screenshots and PDF samples remain historical records. The new captures were made in Linux/Qt offscreen; Times New Roman is preferred in the software, with a local serif fallback where unavailable. The figures do not establish Windows CAD interaction, manufactured specimen performance or Abaqus solver results.

更新后的 Desktop 1.1.4 几何编辑器截图展示肋厚控制与阵列公式；其他明确标注版本的截图与 PDF 样例仍为对应版本的记录。新截图来自 Linux/Qt 离屏环境；软件优先使用 Times New Roman，缺少字体时使用本地衬线字体回退。图件不构成 Windows CAD 交互、加工性能或 Abaqus 求解结果的验证。

The published research archive and citation files remain unchanged. The archived README has a known checksum discrepancy against the original manifest; the other 18 listed files previously matched. [Citation and verification guidance / 引用及复核说明](zh-CN/Verification.md).

