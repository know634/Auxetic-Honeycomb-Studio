[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Material-Library.md) · [FAQ](FAQ.md)

# Material Library · one alloy, seven percentiles

The [FDA resource](https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/additively-manufactured-titanium-6-aluminum-4-vanadium-material-models) and [manual, p. 5](https://origin-cdrh-rst.fda.gov/sites/default/files/2026-08/User%20Manual_Additively%20Manufactured%20Titanium%20%E2%80%93%206%20Aluminum%20%E2%80%93%204%20Vanadium%20Material%20Models.pdf#page=5) describe additively manufactured Ti-6Al-4V ELI, Z-built and HIP-treated, in quasi-static monotonic tension. Each percentile pairs its own E with 15 true stress / equivalent plastic strain points. The table shows the first yield point and necking reference.

| Card | E (MPa) | ν | First yield (MPa) | Neck εpl | Neck σ (MPa) |
|---|---:|---:|---:|---:|---:|
| P1 | 117885 | 0.36 | 816.7 | 0.0208 | 932.1 |
| P15.9 | 124514 | 0.36 | 879.9 | 0.0306 | 1022.7 |
| P25 | 127547 | 0.36 | 922.8 | 0.0329 | 1045.9 |
| P50 | 131436 | 0.36 | 977.6 | 0.0392 | 1094.7 |
| P75 | 134657 | 0.36 | 1001.6 | 0.0447 | 1124.2 |
| P84.1 | 137061 | 0.36 | 1012.2 | 0.0492 | 1147.9 |
| P99 | 137683 | 0.36 | 1054.2 | 0.0604 | 1223.1 |

Archived Desktop 1.0 material card.

![P50 · Property](../../assets/views/card.png)

**P50** · E = 131.436 GPa = 131436 MPa, ν = 0.36. Enter stress first, then plastic strain. Start at `977.6, 0.0000`. The example uses the theoretical density from [3D Systems, p. 2](https://www.3dsystems.com/sites/default/files/2018-03/3d-systems-laserform-ti-gr23%28a%29-datasheet-us-a4-2018.03.21-web.pdf#page=2), 4420 kg/m³ × 10⁻¹² = 4.42 × 10⁻⁹ tonne/mm³. This is a separate assumption from the FDA coupon data.

In [Property](Simulation-Studio.md), copy to Custom. Enter the measured density and record its source. Start plastic strain at zero and increase strictly. Empty data give elasticity only. One point gives perfect plasticity. Check softening and units before writing.

Post-necking hardening is modelled. The cards supply no fracture criterion. Establish separate evidence for compression, cycling, unloading, temperature and strain-rate dependence. The input ν belongs to the alloy. Measure lateral and axial deformation to investigate the effective response of the lattice.

Use solid material density for [mass](Physical-Properties.md). A porous specimen’s apparent density already includes the void fraction. Applying it to the net solid volume would count the voids twice. Check the [model units](Simulation-Studio.md) separately.
