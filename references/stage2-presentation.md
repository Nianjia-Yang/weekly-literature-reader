# Stage 2: Group-Meeting Package & Clean Artifact Export

Run Stage 2 when the user confirms understanding after Stage 1, asks for PPT text / speaking cues / saved notes, or explicitly requests both stages upfront.

Stage 2 delivers three coordinated outputs:
1. **极简 1 页 PPT 汇总卡** (in chat and saved note)
2. **分段提词骨架 + 关键转折句** (in chat and saved note)
3. **干净落盘文件夹** under `outputs/weekly-reading/<YYYY-MM-DD_short-slug>/` with concise Markdown + 1–2 cleanly cropped high-DPI core figure PNGs.

---

## 1. 极简 1 页 PPT 汇总卡

Default to **one compact slide** suitable for a quick group-meeting share or weekly progress slide (expand to multiple slides only if the user explicitly asks).

### Structure
```text
【标题结论】用一句具体的话点出核心方法与实测结果（或核心发现）
- 痛点/定位：旧路线的卡点或本文解决的具体问题
- 核心机制：结构/物理原理或关键设计权衡（保留核心参数或关键词）
- 关键证据：最硬的实测/仿真数据（带单位与条件，标清出处图号）
- 边界/启发：最关键的一个局限或可迁移工程思路（可选，按内容决定是否单列）

建议配图：主图 Fig. X(a-c)（可补 Fig. Y 口头带过）
```

### Rules
- Keep **3–4 informative bullets** (not a dense paragraph, and do **not** artificially chop bullets under 18 characters if doing so destroys technical precision).
- Preserve exact numbers, units, wavelengths, material platforms, and standard abbreviations.
- **No forced templates**: Do **not** inject a mandatory `关键理解：不是X，而是Y` line or reflexive `贡献不在……而在……` contrast.
- **No inflated claims**: Avoid `颠覆性` / `完美` / `世界最佳` / `首次` unless verified directly in the paper.

**Good example:**
```text
单层 DUV SiN 紧凑双偏振波导交叉（16.15 × 16.15 μm²，OL 2026）
- 痛点：单层 SiN 交叉难以同时兼顾 TE₀/TM₀ 双偏振、小尺寸与宽带低串扰
- 设计：32 段宽度 + 总长参数化（特征尺寸 >200 nm），伴随法联合优化 1500–1600 nm 10 个波长点
- 实测：5–30 级联拟合单交叉 IL 为 TE₀ 0.25 dB / TM₀ 0.35 dB，百纳米带宽内 XT < -28 / -31 dB（Fig. 6）
- 边界与启发：工艺容差仅仿真未见晶圆统计；多波长联合目标 + 级联拟合测小损耗可直接复用

建议配图：主图 Fig. 6(a-c)；口头补充 Fig. 1 参数化结构
```

---

## 2. 分段提词骨架 + 关键转折句

Write **glancable speaking cues** for talking naturally to labmates and an advisor—never a monolithic 600-word essay or stiff "今天读的这篇文章……本文首先……最后……" prose.

### Structure (~2–3 minutes total, adjustable if user specifies another duration)
- **0:00–0:30｜切入痛点**
  - 2–3 short spoken bullet cues setting up why the problem matters.
  - Include 1 natural transition sentence into the design (e.g., `“为了绕开这个折中，作者把设计空间收成……”`).
- **0:30–2:00｜指图讲机制与实测**
  - Anchor every cue to the visual on screen using bracketed pointers such as `[指 Fig. 1 截面与 32 段宽度]` or `[指 Fig. 6(a) 级联拟合斜率]`.
  - Spell out the exact causal bridge from mechanism to measured curve, plus 1–2 spoken phrasing hooks for tricky numbers/conditions (e.g., separating simulation vs. experiment, or single-wavelength minimum vs. full-band worst case).
- **2:00–2:30｜收口局限与启发**
  - 1 calm sentence on the real boundary (not a laundry list of disclaimers).
  - 1 concrete takeaway sentence (only if genuinely relevant to the group/user's work).

---

## 3. Clean Artifact Folder & High-DPI Figure Cropping

When executing Stage 2 (or whenever the user asks to save the reading note), create **one** clean folder:

```text
outputs/weekly-reading/<YYYY-MM-DD_short-slug>/
├── weekly_reading.md      # Concise integrated note (Stage 1 + Stage 2, relative image links)
├── fig1_<short-label>.png # Cleanly cropped core figure (300 DPI)
└── fig2_<short-label>.png # Optional second core figure (300 DPI)
```

### Folder Hygiene & Cropping QA
- **Keep the deliverable folder spotless**: Put temporary `extracted_text.txt`, `pdf_summary.json`, and full-page `page-*.png` renders in `tmp/<slug>/`, **never** inside `outputs/weekly-reading/<YYYY-MM-DD_short-slug>/`.
- **Crop cleanly for direct PPT paste**:
  - Render/crop at **300 DPI** (or `fitz.Matrix(300/72, 300/72)`), selecting tight bounding boxes around the actual figure panels (exclude unrelated body columns, headers, footers, and excess blank margins; include or omit caption cleanly depending on whether it helps PPT readability—prefer tight figure panels without long journal caption blocks so the user can drag straight onto a slide).
  - **Visually inspect every cropped PNG** before finishing to verify nothing is clipped (axis labels, tick numbers, legends, panel letters `(a)(b)(c)` must all be intact and sharp).
- **Do not create `.pptx`**: Unless the user explicitly requests a `.pptx` file, stop at Markdown + cropped PNGs.
