"""List the logos that are full app icons with see-through corners.

Most logos sit on a white tile in an entry's header, so dark marks stay
readable on the dark site. A rounded or round app icon already has its own
background, and the white tile shows in its corners. This script finds those
icons (corners transparent, and a solid, roughly square shape) and writes their
ids to media/logos/icons.json. The header leaves the white tile off for them.

It also lists square logos with a colored background of their own (Obsidian's
is black) in media/logos/filled.json. The preview images round their corners
and leave the tile off.

Run it after adding or replacing a PNG logo:

    python scripts/logo_shapes.py          # rewrite the list
    python scripts/logo_shapes.py --check  # fail if the list is out of date

Needs Pillow (pip install pillow).
"""

import argparse
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LOGOS = ROOT / "media" / "logos"
OUT = LOGOS / "icons.json"
FILLED = LOGOS / "filled.json"

# Pillow can't read SVGs, so list the ones that are full app icons by hand
SVG_ICONS = ["resources/markdown-org", "tools/appflowy",
             "tools/composer-md", "tools/dodeca",
             "tools/edgeever",
             "tools/kolada",
             "tools/markjason", "tools/markset",
             "tools/mermaid", "tools/nodes", "tools/pdf-markdown",
             "tools/pellet", "tools/solomd", "tools/tablacognita",
             "tools/tangent-notes", "tools/tine", "tools/trilium-notes",
             "tools/vitepress",
             "tools/vscodium", "tools/wiki-js"]

# PNG icons that need no tile but whose soft shadow, spiky edge, or open shape
# keeps the check below from spotting them
ROUND_ICONS = ["organizations/agile-tortoise", "organizations/freron-software",
               "organizations/rfrmd-word-labs",
               "organizations/white-magic-software",
               "organizations/zensical-llc",
               "resources/flywrite-markdown-glossary", "tools/acreom",
               "tools/binderus", "tools/cloudconvert", "tools/drafting",
               "tools/enso", "tools/eziwiki", "tools/flywrite",
               "tools/jekyll",
               "tools/gnu-emacs",
               "tools/haptic", "tools/hedgedoc", "tools/inkdrop", "tools/jade",
               "tools/mailmate", "tools/markdown-preview", "tools/markmap", "tools/markview",
               "tools/marsedit",
               "tools/masscode", "tools/md-studio", "tools/miaoyan",
               "tools/nuclino", "tools/paperling",
               "tools/portable-markdown", "tools/quarto",
               "tools/simplenote", "tools/tagspaces", "tools/upnote",
               "tools/vs-code", "tools/zensical",
               "tools/bookstack", "tools/gollum", "tools/hackmd"]

# Wide marks with their own background baked in, so the space above and
# below them stays see-through
FILLED_MARKS = ["organizations/commonmark", "resources/commonmark-reference",
                "resources/commonmark-spec", "resources/commonmark-tutorial",
                "tools/markdown-all-in-one", "tools/markdownlint",
                "tools/mdx"]


def is_app_icon(path):
    with Image.open(path) as im:
        alpha = im.convert("RGBA").getchannel("A")
    w, h = alpha.size
    corners = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]
    if any(alpha.getpixel(p) > 20 for p in corners):
        return False
    # Filled at each edge's middle and near each corner: an icon, not a mark
    inside = [(w // 2, 1), (w // 2, h - 2), (1, h // 2), (w - 2, h // 2),
              (int(w * .15), int(h * .15)), (int(w * .85), int(h * .15)),
              (int(w * .15), int(h * .85)), (int(w * .85), int(h * .85))]
    if all(alpha.getpixel(p) > 200 for p in inside):
        return True
    # Or a solid, roughly square shape with a margin, such as an icon with a
    # drop shadow. Letters and line marks fill much less of their box.
    box = alpha.getbbox()
    bw, bh = box[2] - box[0], box[3] - box[1]
    if min(bw, bh) / max(bw, bh) < 0.85 or bw < w * 0.6:
        return False
    hist = alpha.crop(box).histogram()
    return sum(hist[201:]) / (bw * bh) > 0.7


def is_filled(path):
    """True if every edge is solid and not white."""
    with Image.open(path) as im:
        im = im.convert("RGBA")
    w, h = im.size
    edge = [(x, y) for x in (1, w // 2, w - 2) for y in (1, h // 2, h - 2)
            if (x, y) != (w // 2, h // 2)]
    pixels = [im.getpixel(p) for p in edge]
    return all(p[3] > 200 and min(p[:3]) < 235 for p in pixels)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    ids = [f"{p.parent.name}/{p.stem}" for p in LOGOS.glob("*/*.png") if is_app_icon(p)]
    ids = sorted(ids + SVG_ICONS + ROUND_ICONS + FILLED_MARKS)
    filled = sorted(f"{p.parent.name}/{p.stem}" for p in LOGOS.glob("*/*.*")
                    if p.suffix in (".png", ".jpg") and is_filled(p))
    filled = [i for i in filled if i not in ids]
    for out, found in ((OUT, ids), (FILLED, filled)):
        text = json.dumps(found, indent=1) + "\n"
        if not args.check:
            out.write_text(text, encoding="utf-8", newline="\n")
        elif not out.exists() or out.read_text(encoding="utf-8") != text:
            print("Out of date, run scripts/logo_shapes.py", file=sys.stderr)
            return 1
    print(f"OK: {len(ids)} app icons, {len(filled)} with their own background")
    return 0


if __name__ == "__main__":
    sys.exit(main())
