"""Copies the sanitized ERPNext snapshot into docs/data.json for GitHub Pages."""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "sanitized_erpnext_snapshot.json"
DOCS = ROOT / "docs"


def main() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DATA, DOCS / "data.json")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Synced {DATA.name} -> {DOCS / 'data.json'}")


if __name__ == "__main__":
    main()
