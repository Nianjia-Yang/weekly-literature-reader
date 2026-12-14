from __future__ import annotations

import importlib
import json
import os
import sys
from pathlib import Path


CORE_MODULES = {
    "fitz": "PyMuPDF",
    "PIL": "Pillow",
}

OPTIONAL_MODULES = {
    "pdfplumber": "pdfplumber",
    "pypdf": "pypdf",
    "pptx": "python-pptx",
    "docx": "python-docx",
    "openpyxl": "openpyxl",
    "xlsxwriter": "XlsxWriter",
    "numpy": "numpy",
    "pandas": "pandas",
    "scipy": "scipy",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
}


def check_modules(modules: dict[str, str]) -> tuple[bool, list[dict[str, str]]]:
    results: list[dict[str, str]] = []
    all_ok = True

    for module, package in modules.items():
        try:
            imported = importlib.import_module(module)
            version = getattr(imported, "__version__", "")
            results.append(
                {
                    "module": module,
                    "package": package,
                    "status": "PASS",
                    "version": str(version),
                }
            )
        except Exception as exc:  # pragma: no cover - diagnostic script
            all_ok = False
            results.append(
                {
                    "module": module,
                    "package": package,
                    "status": "FAIL",
                    "error": f"{type(exc).__name__}: {exc}",
                }
            )

    return all_ok, results


def main() -> int:
    core_ok, core_results = check_modules(CORE_MODULES)
    optional_ok, optional_results = check_modules(OPTIONAL_MODULES)

    configured = os.environ.get("WEEKLY_READER_PYTHON", "").strip()
    using_configured = False
    if configured:
        try:
            using_configured = Path(sys.executable).resolve() == Path(configured).resolve()
        except OSError:
            using_configured = False

    payload = {
        "overall": "PASS" if core_ok else "FAIL",
        "optional_all_pass": optional_ok,
        "python": sys.executable,
        "configured_python_env": configured or None,
        "using_configured_python": using_configured if configured else None,
        "core_results": core_results,
        "optional_results": optional_results,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if core_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
