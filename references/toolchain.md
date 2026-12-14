# Toolchain Reference

## Python Environment

Resolve Python in this order:

1. Environment variable `WEEKLY_READER_PYTHON` if set (useful when sharing one academic `.venv` across multiple repositories).
2. The current workspace's virtual environment (`.venv/Scripts/python.exe` on Windows or `.venv/bin/python` on macOS/Linux).
3. `python` / `python3` on `PATH`.

Run the diagnostic check from the skill directory if PDF extraction or image cropping fails:

```powershell
# PowerShell (Windows)
python scripts/check_toolchain.py
# Or with a dedicated environment:
& $env:WEEKLY_READER_PYTHON scripts/check_toolchain.py
```

```bash
# Bash / Zsh (macOS / Linux)
python3 scripts/check_toolchain.py
# Or with a dedicated environment:
"$WEEKLY_READER_PYTHON" scripts/check_toolchain.py
```

## Packages

- **Core (required for PDF reading & figure cropping)**:
  - `fitz` (`PyMuPDF` — preferred for text extraction, page rendering, and vector-sharp cropping)
  - `PIL` (`Pillow` — whitespace trimming and image verification)
- **Optional (extended extraction / plotting / Office handoff)**:
  - `pdfplumber`, `pypdf`
  - `numpy`, `pandas`, `scipy`, `matplotlib`, `seaborn`
  - `pptx` (`python-pptx`), `docx` (`python-docx`), `openpyxl`, `xlsxwriter`

Avoid `pdf2image` unless Poppler is separately confirmed; PyMuPDF (`fitz`) has no external binary dependency and handles both text extraction and high-DPI region rendering cleanly.

## Standard PDF Workflow (`tmp/` vs. `outputs/`)

Keep all intermediate artifacts inside `tmp/<slug>/` so `outputs/weekly-reading/` stays clean.

### 1. Stage 1 — Text Extraction & Full-Page Inspection (to `tmp/<slug>/`)
- Extract full text with page markers using `fitz` into `tmp/<slug>/text.txt`.
- Render pages containing key figures at ~150–200 DPI into `tmp/<slug>/page_XX.png` and visually inspect them alongside the caption and Results prose.

### 2. Stage 2 — High-DPI Core Figure Cropping (to `outputs/weekly-reading/<YYYY-MM-DD_short-slug>/`)
- Locate the figure region on its PDF page (using `page.get_image_bbox` / `page.get_drawings()` / block coordinates + visual check against the rendered page).
- Crop directly from the vector PDF using `page.get_pixmap(clip=fitz.Rect(x0, y0, x1, y1), matrix=fitz.Matrix(300/72, 300/72))` so text and curves stay crisp at 300 DPI.
- Trim uneven outer whitespace with `PIL` if needed (leave a small uniform white margin, e.g., 12–20 px), then **visually inspect the final PNG** to confirm axes, legends, and panel letters are unclipped.

## Fallback

If `fitz` or `PIL` is missing in the resolved Python environment, report the missing package (`pip install pymupdf pillow`) or prompt the user to point `WEEKLY_READER_PYTHON` to their academic virtualenv before attempting figure cropping.
