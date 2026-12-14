# Stage 1: Peer-Level Reading Workflow

Use this workflow by default when the user gives a paper to read. Output directly in chat—do **not** write files to `outputs/` unless the user asks to save or moves to Stage 2.

## 1. Source Intake & Verification

Identify and fetch the strongest primary source first:

1. **Local PDF or Zotero attachment**: Extract text and render relevant pages to `tmp/<slug>/` using PyMuPDF (`fitz`) via the Python environment configured in `references/toolchain.md`.
2. **arXiv / DOI / publisher URL**: Fetch the full text (PDF, HTML, or arXiv source) and inspect figures directly.
3. **Pasted notes or existing reading note**: Treat as secondary unless the user confirms it is the only source.

**Hard stop rule**: If you only have a title, abstract, or metadata, report exactly what you could access, try to obtain the full text, and if unavailable, pause and ask the user for the PDF or key pages. Do not extrapolate full-paper mechanisms or figure details from an abstract.

When inspecting figures:
- Always view the actual rendered figure image alongside its caption and the corresponding Results paragraphs.
- Check axis labels, log/linear scales, error bars, baseline definitions, and whether plotted curves are analytical, simulated, or measured.

## 2. Stage 1 Structure (One Continuous Storyline)

Keep the reading note unified and non-repetitive. Do not duplicate the same summary or number list across separate boxes.

### 1) 极简元信息与一句话定性
- **3–4 compact lines**: Title (English), Authors / Venue & Year / DOI or arXiv ID, Evidence type (e.g., 理论 + 3D-FDTD + 200 mm Si₃N₄ 流片实测), Source scope (e.g., 已读全文及主图；若缺 Supplement 1 顺带一句说明).
- **一句话定性**: One plain, direct Chinese sentence stating what the paper achieved and where it sits—avoid formulaic "通过 X 实现 Y 但受 Z 限制" or "本文首先……最后……".

### 2) 痛点、旧法卡点与真实定位
- What engineering or physical bottleneck motivates the paper, and *why* existing approaches hit a wall.
- **Fair positioning vs. prior art**: Where does this paper genuinely beat prior work, and where is it trading one metric for another (or comparing under narrower conditions, e.g., single wavelength, single polarization, different layer stack, simulation-only)? Use the paper's comparison table or cited benchmarks when available.

### 3) 核心巧思、物理机制与设计权衡
- Focus on **why**, not just a chronological list of steps:
  - Why this material stack, geometry, parameterization, or system architecture?
  - What was sacrificed to gain what (e.g., design freedom vs. DUV manufacturability, bandwidth vs. footprint, pump power vs. gain flatness)?
- **Key equations**: Include only the equations that drive the physical mechanism or optimization objective. Explain the physical role of each key term, the governing regime, and the boundary conditions—skip textbook derivations.
- Add a 1–2 sentence intuitive explanation only when a concept comes from outside optics/photonics.

### 4) 关键图“看门道”与工艺/测试细节
Select **2–3 figures** that carry the paper's core logic (typically 1 mechanism/structure figure + 1 main experimental/result figure + 1 optional comparison/robustness figure).

For each figure, integrate text, visual inspection, and numbers in one place (do **not** create a redundant "主要结果" section afterward):
- **看门道**：Point out what matters visually—curve inflections, slope fits, baseline references, mode overlap, noise floor, or how the plotted metric is actually extracted (e.g., cutback / cascaded linear fit vs. single-device subtraction).
- **工艺与测试细节**：Fold in concrete platform parameters (film thickness, etch/cladding, coupling scheme, measurement setup, wavelength/temperature range) and explain any gap between simulation and measurement.
- **关键数据与条件**：Quote key numbers right alongside the figure that proves them, always paired with units and conditions (and explicitly tagged as 理论 / 仿真 / 实测).

### 5) 真局限与对我课题的启发
- **真局限（集中写一次，客观冷静）**：List only substantive boundaries that affect validity, reproducibility, or deployment (e.g., missing wafer statistics, tolerance checked only in simulation, unreported reflection/PDL, missing Supplement parameters). Do not sprinkle disclaimers earlier in the note.
- **对我课题的启发（有则写，无则省）**：When genuinely transferable to the user's integrated-photonics work (Si₃N₄ ultra-low-loss chips, EDWA/EDFA, wafer-scale integration, WDM, microrings, spiral waveguides, SSCs, TFLN-Si₃N₄ coupling, GDSFactory, COMSOL/FDTD, process & testing), write 2–4 concrete, actionable takeaways (e.g., parameterization strategy, loss-extraction layout, multi-wavelength FOM, packaging feedback loop). If the paper has no real bridge to this profile, state that in one line or omit the subsection rather than stretching a connection.

## 3. Stage 1 Closing Handoff

End Stage 1 with one short line inviting the next step—for example:
- asking whether the user wants to drill into a specific figure, formula, or fabrication/testing detail; or
- asking whether to proceed to **Stage 2** (极简 1 页 PPT 汇总卡 + 分段提词骨架 + 裁剪高清主图落盘).

## 4. Stage 1 Quality Check

Before responding, verify:
- Full text and actual figure images were inspected (or the workflow paused appropriately).
- No textbook optics analogies were used for standard photonics concepts.
- No explicit `高/中/低相关` badge or redundant 10-section repetition remains.
- Theory, simulation, experiment, and your interpretation are clearly distinguished.
- Key numbers carry units and test conditions and are not repeated in multiple sections.
- Limitations appear once calmly rather than scattered as defensive caveats.
- No files were written into `outputs/` during Stage 1 unless explicitly requested.
