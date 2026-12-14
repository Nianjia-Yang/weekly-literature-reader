---
name: weekly-literature-reader
description: Chinese-first two-stage literature reading skill for optical and integrated-photonics researchers. Use when the user asks for 每周文献阅读, 文献分享, 组会读 paper, reading a paper/PDF/DOI/arXiv/Zotero item, dissecting a paper's storyline, design tradeoffs, physics, and key figures, or producing a concise one-page PPT summary card, timed speaking cues, and cropped high-DPI figures. Default Stage 1 outputs peer-level reading notes directly in chat; Stage 2 (on demand) generates slide card, talk cues, and a clean folder under outputs/ with cropped figures. Never generate a .pptx unless explicitly requested.
---

# Weekly Literature Reader

Turn one user-provided paper into a sharp, peer-level Chinese reading walkthrough—and, when requested, a concise one-page group-meeting kit with cropped high-DPI figures.

## Two-Stage Rhythm

1. **Stage 1 — 真正读懂论文（默认）**
   - Deliver directly in chat. Do **not** create deliverable folders under `outputs/` yet (keep any temporary PDF text extraction or page renders in `tmp/`).
   - Read `references/stage1-reading.md` and walk through the paper in one continuous, non-repetitive storyline: minimal metadata + one-sentence positioning → pain point & fair comparison vs. prior art → core idea, physics, & design tradeoffs → key figures & fabrication/testing details → real limitations & genuine research takeaways.
   - Close Stage 1 by asking whether the user wants to dig deeper into any figure/equation/detail or move to Stage 2.

2. **Stage 2 — 汇报材料与干净落盘（按需，或用户一开始就明确要求）**
   - Read `references/stage2-presentation.md`.
   - Deliver: (a) a compact **one-page PPT summary card** (conclusion title + 3–4 informative bullets + suggested figure), and (b) **timed speaking cues + natural transition lines** anchored to specific figures/curves (not a wall of essay prose).
   - Save one clean folder under `outputs/weekly-reading/<YYYY-MM-DD_short-slug>/` containing the concise Markdown note and 1–2 cleanly cropped, visually verified high-DPI PNGs of the core figures ready to drag into PowerPoint. Keep temporary extraction/full-page renders out of that folder.

## Non-Negotiable Grounding Rules

- **Full text first**: Always open and read the relevant sections of the full paper before explaining its storyline, physics, or results.
- **Inspect actual figures**: Whenever interpreting a figure, visually inspect the rendered figure image together with its caption and the matching Results paragraphs—never paraphrase captions blind.
- **Stop if full text is missing**: If only a title, abstract, or secondary notes can be retrieved, state clearly what was actually read and try to locate the full text (local PDF, Zotero attachment, arXiv, publisher page). If still unavailable, pause and ask the user for the PDF or relevant pages. Give an abstract-only summary only if the user explicitly accepts it.
- **Pin claims to evidence**: Cite section numbers, figure/panel labels, or equation numbers. Separate theoretical prediction, numerical simulation, experimental measurement, and your own physical interpretation. Always verify numeric definitions and test conditions before quoting numbers.

## Reader Baseline & Research Profile

- Assume the reader is an **optics / integrated-photonics researcher**. Skip textbook analogies for standard optics and photonics concepts; go straight into physical mechanisms, design tradeoffs, process constraints, and measurement details. Add a 1–2 sentence intuitive explanation only for unfamiliar cross-disciplinary concepts.
- Do **not** output explicit `高相关 / 中相关 / 低相关` triage badges or "推荐阅读深度" boilerplate.
- User's active research profile (for genuine takeaways at the end of Stage 1): ultra-low-loss Si₃N₄ photonic chips, EDWA/EDFA, wafer-scale photonic integration, WDM, microrings, spiral waveguides, SSCs, TFLN-Si₃N₄ coupling, GDSFactory, COMSOL/FDTD, process development, and device testing.
- Connect back to this profile **only** when a mechanism, parameterization, process route, or measurement method is genuinely transferable. If the paper is far outside this area, skip forced connections.

## Writing Style

- Write in clear, natural Chinese while preserving English paper titles, standard technical terms, abbreviations, formulas, variables, wavelengths, and units.
- **Lead with direct claims**: State what the paper does, why the design works, and what the data shows—like a sharp colleague explaining a paper, not an AI negotiating with an imagined reviewer.
- **State limitations once, calmly**: Put real methodological, scope, or experimental boundaries in the dedicated limitations section. Do not scatter defensive disclaimers (`不能直接证明` / `未覆盖` / `需谨慎`) across every paragraph and figure bullet.
- **Cut template and AI filler**:
  - Avoid reflexive fake contrasts (`不是 X，而是 Y`, `贡献不在……而在……`) unless correcting a genuine misconception.
  - Avoid warm-up throat-clearing (`接下来让我们深入看看`, `本文首先……然后……最后……`).
  - Avoid repeating the same numbers and takeaways across multiple sections.
  - Avoid forcing 3-item lists when 2 or 4 items fit the facts better.

## Routing & Toolchain

- **PDF extraction, visual inspection, and figure cropping**: Read `references/toolchain.md` and use the configured Python environment (`WEEKLY_READER_PYTHON`, active `.venv`, or `python` with PyMuPDF `fitz` and `PIL`). Run `scripts/check_toolchain.py` if an environment error occurs.
- **Full bilingual translation or paragraph-level source grounding**: Hand off to `nature-reader`.
- **Actual `.pptx` file generation**: Only when the user explicitly asks for a PowerPoint file, finish the reading logic first and then hand off to `nature-paper2ppt`. Otherwise keep deliverables textual + cropped PNGs.

## References

- `references/stage1-reading.md`: Source intake, Stage 1 five-part storyline, peer-level depth checklist.
- `references/stage2-presentation.md`: One-page PPT card pattern, timed speaking cues, clean `outputs/` packaging and figure-cropping QA.
- `references/toolchain.md`: Portable Python environment configuration (`WEEKLY_READER_PYTHON` / active `.venv`), PyMuPDF commands, and `tmp/` vs. `outputs/` hygiene.
