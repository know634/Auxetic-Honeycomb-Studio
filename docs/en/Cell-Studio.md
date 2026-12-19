[AHS Desktop](../../README.md) · [简体中文](../zh-CN/Cell-Studio.md) · [FAQ](FAQ.md)

# Cell Studio · from ring to specimen

Open `012-hexachiral.auxjson` in Desktop and save a copy. Use r = 10, ℓ = 20, wall t = 0.5 and depth = 30 mm. The atlas uses first presets, so dimensions there may differ.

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
