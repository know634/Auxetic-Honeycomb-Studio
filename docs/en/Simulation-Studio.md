[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Simulation-Studio.md) · [FAQ](FAQ.md)

# Simulation Studio · 005 Double Arrowhead

Open `CAE-005-qs.auxjson` in Desktop for the 12 × 8 example. To change geometry, prepare a supported specimen in [Cell Studio](Cell-Studio.md) and send it again. 49 of 60 presets support Abaqus/CAE preprocessing model-generation scripts. Four ideal-hinge and seven spatial-strut presets require separate modelling choices. See [coverage by ID](Library38.md).

![005 · 12 × 8 · Desktop 1.1.2](../../assets/views/simulation005-EN.png)

The current capture shows the 1.1.2 controls. Compare the [archived planar view from 1.0](../../assets/views/property.png) to check the same array count.

## Seven decisions before export

1. **Part** — Inspect connectivity in the complete shell sketch. Distinguish extrusion depth from shell thickness. The two platens are discrete rigid parts.
2. **Property** — Review the [material source](Material-Library.md), units, section coverage and integration points.
3. **Assembly** — Inspect reference points and clearance along −Z. Initial height is about 295.632 mm here.
4. **Step** — In Explicit, set duration, field frames and history sampling separately. Check added mass if scaling is enabled.
5. **Interaction** — General contact includes self-contact. Check hard normal contact with separation. The example friction coefficient is 0.2.
6. **Load** — Fix the lower plate and guide the upper one. Choose smooth displacement, prescribed speed or initial velocity followed by free axial motion.
7. **Mesh** — Set specimen and platen seeds independently. Check curved regions, element quality and unmeshed faces in CAE.

## Keep each run together

Export the preprocessing model-generation script (Pre) and run it in Abaqus/CAE 2026. Keep the original script beside its model. The recorded example ends with a saved model of 135,360 + 612 + 612 = **136,584 elements**. Check the mesh, constraints and first contact, run a data check and submit the job yourself. Compare at least two mesh sizes and rates when studying sensitivity.

Desktop 1.0 model-creation record, check V6. This capture documents model creation and saving only. [Evidence and limits](Verification.md)

![005 · Abaqus/CAE](../../assets/views/cae.png)

Generate the post-processing script (Post) from the same preprocessing configuration, run it in Abaqus and select the matching job output database (ODB). Import the CSV in **08 Results**. Verify the job, step, reference points, time coverage and completion status independently. Check several raw samples against the ODB. A two-column XY file can also be plotted directly without inferring dimensions or units.

For guided compression, δ = U3(lower) − U3(upper) − reference closure. Default closure is twice the per-side gap. With upper drive F = −RF3(upper), use ε = δ/H₀ and σ = F/(W × D), where W and D are initial gross width and depth. For free impact verify contact force separately.

## Synthetic 2 × 2 example · no solver evidence

Archived Desktop 1.0 plotting example.

![Synthetic data · no solver evidence](../../assets/views/synthetic.png)

Open `Synthetic_Results.csv`. The drive integral is about 6.500 J while the global work change is 0.001 J. Use this discrepancy to practise checking force signs, units, work sources and the shared time interval. For quasi-static studies, inspect specimen kinetic versus internal energy alongside deformation and rate sensitivity. Export PNG, SVG or PDF, or build an A4 report.
