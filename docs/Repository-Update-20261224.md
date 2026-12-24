# Repository documentation update · 2026-12-24

Baseline: `4997f50d79efa062f59c25d1cf65137e5fe5339a` (`main`). Desktop 1.1.4 · Library38 2.7.1 · Research companion 1.1.0.

## Scope / 范围

- Bilingual product navigation and guides, focused on mechanical metamaterials; specialized design, characterization, manufacture and supported simulation workflows.
- Five generated SVG illustrations (including the replacement section publication layout). Rebuild with `python tools/draw_readme_diagrams.py` (standard library; documentation graphics only, not the Desktop geometry kernel).
- Actual 1.1.4 project and analysis exports in [examples/geometry-editor](../examples/geometry-editor/README.md), plus archived 1.1.3 screenshots and 1.1.4 offscreen captures.
- No changes to the research archive, citation, Library38 catalogue or its geometric images. Only the Desktop version heading in LICENSING.md changed; pricing and terms are unchanged.

中英文入口与专题围绕力学超材料研究工作流更新，新增代码生成的五份 SVG、实际工程及分析导出、存档截图。科研归档、引用、构型库及授权条款保持不变。图件生成脚本仅用于文档，不含桌面版几何内核。

## Validation / 验证

- All repository-relative Markdown links and Markdown anchor references checked; all PNGs decode and SVGs parse. Five new SVGs regenerate deterministically and were rendered for visual inspection.
- Public `verification/check.py`, `section_check.py` and 36 unittest tests ran successfully; no research files modified.
- Sample DXF read back with ezdxf: audit clean, R2018/mm, 12 closed section loops, independent analysis layers, three native centre POINT entities. Independent contour integration: area 500.000000509 mm²; hull area 4405.722729223 mm²; hull perimeter 267.586871632 mm. Non-coincident envelopes and centres in a trimmed re-entrant patch; publication layout derived from the original vector export.
- Sample SVG parsed: section, envelope and axis groups; editable original vector text with Times New Roman declaration. Project contains six independent instance multipliers.
- Base archive checksum discrepancy: `verification/README.md` already differs from its SHA256SUMS entry at the pinned commit; the other 18 entries match. Both original README and original manifest are preserved byte-for-byte. See [verification guide](en/Verification.md).

公开复核 36 项测试通过，内部链接/锚点、图件、示例工程倍率、实际 SVG 图层和 DXF 实体读回均检查。科研归档 README 在原基线已有摘要差异，其余 18 项一致，原归档及清单均保留。未重新核验外部站点可用性、目标 Windows CAD 交互、实际加工或 Abaqus 求解；不将本次资料验证等同于软件全面回归或力学性能验证。

This is a documentation update, not a Desktop distribution. The ZIP excludes Git metadata; the maintainer handles local overwrite, commit and push.
