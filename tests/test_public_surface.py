#!/usr/bin/env python3
"""Public regression checks for the SPOLFO disclosure boundary."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

BANNED = [
    "S" + "UBJECT " + "P" + "REDICATE " + "O" + "BJECT",
    "L" + "ANGUAGE " + "F" + "UNCTION " + "O" + "UTCOME",
    "S:P:O",
    "L:F:O",
]
TEXT_SUFFIXES = {".md", ".py", ".html", ".svg", ".json", ".txt"}

def test_no_private_expansion() -> None:
    hits = []
    for path in ROOT.rglob("*"):
        if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES and path.name != Path(__file__).name:
            text = path.read_text(encoding="utf-8", errors="ignore")
            for phrase in BANNED:
                if phrase.lower() in text.lower(): hits.append(f"{path.relative_to(ROOT)}: {phrase}")
    assert not hits, "Private expansion leaked:\n" + "\n".join(hits)

def test_public_module_runs() -> None:
    subprocess.run([sys.executable, str(ROOT / "src" / "spolfo_public.py")], check=True, capture_output=True, text=True)

if __name__ == "__main__":
    test_no_private_expansion(); test_public_module_runs(); print("public surface: PASS")
