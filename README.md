# Weekly Literature Reader

面向光学与集成光子学研究者的**两阶段中文文献精读 Skill**（适用于 Codex / Agent Skills 生态）。

设计目标是解决常见 AI 读论文的四个痛点：**模块臃肿重复、科普腔太重讲不透设计权衡、满屏“不是 X 而是 Y”和防御性免责声明、产物不好直接上组会 PPT**。

## 核心工作流（Two-Stage Rhythm）

### Stage 1：真正读懂论文（默认，仅在对话中输出）
不提前建文件夹，也不堆砌 10 个重复板块，按一条连贯故事线讲透：
1. **极简元信息与一句话定性**：标题、出处、证据类型 + 一句直白定位。
2. **痛点、旧法卡点与真实定位**：原有路线为什么卡壳、本文与前人工作的真实对比边界。
3. **核心巧思、物理机制与设计权衡**：为什么选这套结构/材料/参数、牺牲了什么换了什么、关键方程的物理意义。
4. **关键图“看门道”与工艺/测试细节**：必须打开原文并**实看原图**，将曲线拐点、基线、测试条件、损耗提取方法、仿真与实测差异直接融在 2–3 张核心图解读中。
5. **真局限与对我课题的启发**：局限集中、平静地说一次；启发只在确实可迁移时才写，不硬扯。

### Stage 2：汇报材料与干净落盘（按需触发）
在你确认读懂或主动要求出汇报材料后触发：
- **极简 1 页 PPT 汇总卡**：标题结论 + 3–4 条有信息量的短句（无机械字数切碎、无强行“不是 X 而是 Y”）+ 建议配图。
- **分段提词骨架 + 关键转折句**：按 `0:00–0:30` / `0:30–2:00` / `2:00–2:30` 拆出脱稿提词，明确标出 `[指 Fig. X 某条曲线]` 的转折句。
- **干净落盘**：在 `outputs/weekly-reading/<YYYY-MM-DD_short-slug>/` 生成精简 `weekly_reading.md` 与 **1–2 张 300 DPI 高清裁剪主图 PNG**（直接拖进 PPT），临时文本和整页截图留在 `tmp/`。

## 纪律与写作风格

- **读原文底线**：先读全文、逐图实看原图与图注；区分理论预测、仿真、实测与个人解释；拿不到全文时暂停并请用户提供 PDF，不靠摘要瞎编。
- **同行基线**：默认读者具备光学/集成光子基础，跳过常规光学教科书科普，只对跨学科生僻词补 1–2 句直觉解释。
- **去模板与去防御腔**：直说判断；局限只集中写一次；避免反射性假对比、起跑式铺垫和强凑三段式。

## 目录结构

```text
weekly-literature-reader/
├── SKILL.md                          # 核心指令、底线纪律与路由
├── agents/
│   └── openai.yaml                   # Codex Skill 元信息与默认 prompt
├── references/
│   ├── stage1-reading.md             # Stage 1 精读流程与同行深度标准
│   ├── stage2-presentation.md        # Stage 2 一页 PPT 卡、提词骨架与裁图规范
│   └── toolchain.md                  # Python / PyMuPDF 环境与裁图流程
└── scripts/
    └── check_toolchain.py            # 依赖自检脚本
```

## 安装与使用

### 1. 安装到 Codex Skills 目录

```bash
git clone https://github.com/Nianjia-Yang/weekly-literature-reader.git ~/.codex/skills/weekly-literature-reader
```

Windows PowerShell：

```powershell
git clone https://github.com/Nianjia-Yang/weekly-literature-reader.git "$HOME\.codex\skills\weekly-literature-reader"
```

### 2. 配置 PDF 与裁图依赖（推荐）

核心依赖仅需 `PyMuPDF` 与 `Pillow`：

```bash
pip install pymupdf pillow
```

如果你在多个项目间复用同一个 Python 虚拟环境，可设置环境变量 `WEEKLY_READER_PYTHON` 指向该环境的解释器，然后运行自检：

```bash
python scripts/check_toolchain.py
```

### 3. 自定义研究方向画像

[SKILL.md](SKILL.md) 中默认内置了一套集成光子学（Si₃N₄、EDWA/EDFA、WDM、微环、TFLN-Si₃N₄ 耦合等）的研究方向画像，用于 Stage 1 末尾生成可迁移启发。你可以按自己的课题直接修改 `Reader Baseline & Research Profile` 段落。

### 4. 在 Codex 中触发

直接把论文 PDF、arXiv/DOI 链接或 Zotero 附件交给 Codex，并说明：

> 用 `$weekly-literature-reader` 帮我精读这篇论文

读完并追问完细节后，继续说：

> 进入第二阶段，帮我出一页 PPT 文字、提词骨架并把主图裁出来存到 outputs/
