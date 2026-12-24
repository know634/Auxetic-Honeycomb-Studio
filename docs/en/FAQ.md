[AHS Desktop](../../README.md) · [简体中文](../zh-CN/FAQ.md) · [FAQ](FAQ.md)

# FAQ

### How do I get the application?

Start with [eligibility, purchase links and existing-order checks](../../LICENSING.md). Both options cover study, teaching demonstrations and non-commercial research. Verify CasADi / METIS 4.0 eligibility before ordering or initializing, even if you skip STEP. GitHub provides the public companion only.

### How do I start on Windows x64?

Extract the desktop release to an empty permanent folder. Online, run either `01_Initialize_China.bat` or `01_Initialize_Global.bat` once. After Ready, use `02_Launch.bat` offline. If a parent directory was renamed and the runtime reports a move, save projects separately, extract the original release to a fresh folder and initialize there.

### Do I need Abaqus?

Only for the Abaqus workflow. Run preprocessing (Pre) model-generation and post-processing (Post) scripts in separately obtained Abaqus/CAE 2026. [Design](Cell-Studio.md), [exchange](Export-Formats.md) and CSV plotting work independently.

### Can custom curves directly generate compression-model scripts?

[Geometry Editor](Geometry-Editor.md) edits 32 planar architectures and custom geometry for export; custom compression models must be prepared separately in external CAE software. [Simulation Studio](Simulation-Studio.md) accepts supported Cell Studio specimens only. See [the 49 supported presets](Library38.md) and [material sources](Material-Library.md).

### How can I check the examples without Desktop?

From the repository root with Python 3.10+ and the standard library, run the following.

~~~shell
cd verification
python check.py
python section_check.py
python -m unittest discover -v
~~~

The [36 tests](Verification.md) use the standard library. They include a net-area calculation from stored boundaries. Solver execution is outside their scope.

### Why is PDF disabled?

Input changes start a trial. An orange update message means the table may still show the previous result. Wait for the final values and check for warnings. For a comparison without installation, download a [sample sheet](Engineering-Reports.md).
