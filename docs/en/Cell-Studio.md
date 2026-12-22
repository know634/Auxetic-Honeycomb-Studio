[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Cell-Studio.md) · [FAQ](FAQ.md)

# Cell Studio · from ring to specimen

Open `012-hexachiral.auxjson` and save a copy. It starts in **paper**. To reproduce the historical S1 view below, switch to **legacy / 046** with r = 10, half-rib ℓ = 20, wall t = 0.5 and depth 30 mm. The first contact for a horizontal repeat lies below the centreline.

![012 · A1–M0](../../assets/views/s1.png)

1. **Anchors** — Find centre O, contact A1 and half-rib end M0. Measure r to the ring centreline.
2. **Derivation** — Check the right angle at A1 in the [triangle](Derivations.md).
3. **Strokes** — Follow the ring and six half-ribs. The colours separate the base set from its opposites.
4. **Tiling** — Follow one rib into the next cell. Inspect the midpoint join and the staggered rows.
5. **Array** — Set 12 × 8. Check the ends at the perimeter. Compare Section and Solid to distinguish wall thickness from extrusion depth.
6. **Assembly** — Choose a load axis and inspect the physical envelope. Height H and per-side gap g give a platen separation of H + 2g.

## Change just the radius

| r (mm) | ℓ (mm) | Full rib / 整肋 (mm) | Pitch / 中心距 (mm) | T₂,y (mm) |
|---:|---:|---:|---:|---:|
| 10 | 20 | 40 | 44.72136 | 38.72983 |
| 15 | 20 | 40 | 50.00000 | 43.30127 |

The contacts and row spacing update with r. Check the new footprint against your fixture. Changing t alone preserves the wire but may close small holes.

Send the supported assembly to [Simulation Studio](Simulation-Studio.md). A successful send replaces the single active snapshot, so save the previous project first. For manufacturing use [geometry export](Export-Formats.md). Try `008-pruned.auxjson` for free ends or `034-bcc.auxjson` for a spatial ISO view.

## Inspect the finite boundary

Return to **paper**. Set r = 5, ℓ = 12.5, t = 1.5 and depth = 25 mm. The horizontal repeat starts at the upper contact. Set 3 × 3 and half edges. On the **Finite array** toolbar open the properties window. Switch between the current cell and its array above the preview. For 001–032 the inspector shows a section. Its solid metrics use the extrusion depth. For 033–038 compare Wire and Solid, overlay the wire and rotate about Z in ISO. XY, XZ and YZ are fixed projections. The array excludes platen gaps, platens and end trimming. The inspector does not import material from Simulation Studio.

![012 · paper array, principal moments and contour overlay](../../assets/views/properties012-EN.png)

Compare the [calculation sheet](Engineering-Reports.md) with the [reference window](Physical-Properties.md). The 3 × 3 sheet and the 2 × 2 regression row have different boundaries.
