[AHS Desktop](../../README.md) · [简体中文](../zh-CN/FAQ.md) · [FAQ](FAQ.md)

# FAQ

### How do I get the application?

[Email Genrong Xu](mailto:know634@foxmail.com) with your intended workflow and target format. The GitHub archive contains guides and research materials. [Licensing](../../LICENSING.md) distinguishes the commercial application, scripts and documentation.

### How do I start on Windows x64?

Extract the desktop release to an empty permanent folder. Online, run either `01_Initialize_China.bat` or `01_Initialize_Global.bat` once. After Ready, use `02_Launch.bat` offline. If a parent directory was renamed and the runtime reports a move, save projects separately, extract the original release to a fresh folder and initialize there.

### Do I need Abaqus?

Only for the Abaqus workflow. Run Pre and Post in separately obtained Abaqus/CAE 2026. [Design](Cell-Studio.md), [exchange](Export-Formats.md) and CSV plotting work independently.

### Can I send an edited curve to compression?

[03](Geometry-Editor.md) edits 32 planar motifs and custom geometry for export. [02](Simulation-Studio.md) accepts supported snapshots from 01. See [the 49 supported presets](Library38.md) and [material sources](Material-Library.md).

### How can I check the examples without Desktop?

From the repository root with Python 3.10+ and the standard library, run the following.

~~~shell
cd verification
python check.py
python -m unittest -v test_checks
~~~

Compare [the derivations](Derivations.md) with the [recorded observations](../../verification/README.md). The checks cover geometry and stored section counts. They do not run a solver.
