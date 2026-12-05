"""Build the slides and cheat sheets with Marp.

    python scripts/build_outputs.py slides     # every deck: HTML, PDF, PowerPoint
    python scripts/build_outputs.py handouts   # both cheat sheets: PDF
    python scripts/build_outputs.py purple     # every deck in the old purple theme: PDF, PowerPoint

Output goes to dist/ unless the OUT_DIR environment variable names another
folder. The purple decks land in <out>/purple/. The package.json scripts call
this, so `npm run build` works as before.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(os.environ.get("OUT_DIR") or ROOT / "dist")
DECKS = [
    "course/markdown-101/deck.yml",
    "course/markdown-101/editions/microsoft-deck.yml",
    "course/markdown-201/deck.yml",
]
DECK_NAMES = ["markdown-101", "markdown-101-microsoft", "markdown-201"]
HANDOUTS = {
    "course/markdown-101/cheatsheet.md": "markdown-cheatsheet.pdf",
    "course/markdown-101/editions/microsoft-cheatsheet.md": "markdown-cheatsheet-microsoft.pdf",
}


def run(*args):
    print(">", " ".join(str(a) for a in args), flush=True)
    subprocess.run([str(a) for a in args], cwd=ROOT, check=True)


def marp(*args):
    marp_bin = shutil.which("marp", path=str(ROOT / "node_modules" / ".bin"))
    if not marp_bin:
        sys.exit("Marp CLI not found. Run `npm install` first.")
    run(marp_bin, "--no-stdin", *args)


def decks():
    run(sys.executable, "scripts/build_deck.py", "--out-dir", OUT, *DECKS)


def slides():
    decks()
    for name in DECK_NAMES:
        md = OUT / f"{name}.md"
        marp(md, "-o", OUT / f"{name}.html")
        marp(md, "--pdf", "-o", OUT / f"{name}.pdf")
        marp(md, "--pptx", "-o", OUT / f"{name}.pptx")


def handouts():
    for src, pdf in HANDOUTS.items():
        marp(src, "--pdf", "-o", OUT / pdf)


def purple():
    """The decks set the green-screen theme. This builds them in the purple one."""
    decks()
    for name in DECK_NAMES:
        md = OUT / f"{name}.md"
        marp("--theme", "markdown101", md, "--pdf", "-o", OUT / "purple" / f"{name}.pdf")
        marp("--theme", "markdown101", md, "--pptx", "-o", OUT / "purple" / f"{name}.pptx")


STEPS = {"slides": slides, "handouts": handouts, "purple": purple}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in STEPS:
        sys.exit(__doc__)
    OUT.mkdir(parents=True, exist_ok=True)
    STEPS[sys.argv[1]]()
