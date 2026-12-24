[AHS Desktop](../../README.md) · [简体中文](../zh-CN/AI-assisted-Development.md) · [FAQ](FAQ.md)

# AI for Science · Deterministic geometry for research

AHS runs without a large language model. Parametric cell coordinates are computed by deterministic geometry algorithms and can be checked independently against equations and public research data. Researchers with separately licensed Desktop engineering source may also use a local AI assistant for parametric experiments and result checks; consult the accompanying licence, development guide and third-party notices first.

## Parametric geometry check (requires licensed Desktop source)

> Use the local 005 atlas preset. Run the project constructor and export the actual node positions and repeat vectors. Draw the unit and a 4 × 4 repeat from those values. Change only w from 12 to 15 mm. Report the two horizontal pitches and any seam error. Keep project sources unchanged.

1. **005** · Inspect `src/library38/cell_005.py` and `src/core/array.py` in the separately supplied Desktop project. At α = 60° and β = 38°, the pitch is 2w. Expect 24 and 30 mm. Verify the vertical offset independently with the equation below.

$$
\Delta=w(\tan\alpha-\tan\beta).
$$

2. **010** · Repeat with `src/library38/cell_010.py` and the paper preset. Preserve six 120° arcs and three straight links. Check the ring radius, tangency and horizontal repeat against the [catalogue](../../verification/results/catalogue.csv). A plausible-looking polyline can hide a broken arc.
3. Save inputs, version, units, tolerances and residuals with the plot. Record failures. Recheck the geometry before drawing conclusions about behaviour.

The prompt is an example. The source paths refer to Desktop. For a public-only exercise ask for an independent check of 006 from [the archived coordinates](Verification.md). Before sending any code or data outside your environment, check [licensing](../../LICENSING.md), confidentiality obligations and the provider’s retention policy. Use local tools if authorization is unclear.
