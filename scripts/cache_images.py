#!/usr/bin/env python3
"""Save our own copy of every photo that a reference entry loads from another site.

Finds entries whose `image` is a web address, downloads the picture to
media/people/<slug>.jpg, and points `image` at that copy. Photos larger than
400 pixels on the short side are scaled down. See-through pictures stay PNG.

Usage:
    python scripts/cache_images.py                # every entry
    python scripts/cache_images.py ana-gelez iko  # only these slugs

Needs Pillow (pip install pillow). Then run build_references.py.
"""
import io
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageCms, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = ROOT / "media" / "people"
SHORT_SIDE = 400
IMAGE_RE = re.compile(r"""^(image:[ \t]*)["']?(https?://[^\s"']+)["']?[ \t]*(?=\r?$)""", re.M)


def download(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def prepare(data):
    """The picture upright, in sRGB, and scaled down. Returns (image, file extension)."""
    im = Image.open(io.BytesIO(data))
    profile = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im)
    see_through = im.convert("RGBA").getchannel("A").getextrema()[0] < 255
    if profile and im.mode == "RGB":
        im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(profile)), ImageCms.createProfile("sRGB"))
    im = im.convert("RGBA" if see_through else "RGB")
    scale = SHORT_SIDE / min(im.size)
    if scale < 1:
        im = im.resize([round(side * scale) for side in im.size], Image.Resampling.LANCZOS)
    im.info.clear()  # no location or camera details in our copy
    return im, "png" if see_through else "jpg"


def cache(path, url):
    try:
        im, ext = prepare(download(url))
    except Exception as e:
        return f"{path.stem}: {url}: {e}"
    target = PHOTOS / f"{path.stem}.{ext}"
    if target.exists():
        return f"{path.stem}: {target.relative_to(ROOT).as_posix()} already exists. Delete it to replace it"
    im.save(target, **({"quality": 88} if ext == "jpg" else {}))
    text = path.read_bytes().decode("utf-8")
    text = IMAGE_RE.sub(lambda m: f"{m[1]}/{target.relative_to(ROOT).as_posix()}", text, count=1)
    path.write_bytes(text.encode("utf-8"))
    return None


def main():
    wanted = set(sys.argv[1:])
    jobs = []
    for path in sorted((ROOT / "references").glob("*/*.md")):
        m = IMAGE_RE.search(path.read_bytes().decode("utf-8"))
        if m and (not wanted or path.stem in wanted):
            jobs.append((path, m[2]))
    with ThreadPoolExecutor(8) as pool:
        problems = [p for p in pool.map(lambda job: cache(*job), jobs) if p]
    print(f"{len(jobs) - len(problems)} photo(s) saved, {len(problems)} problem(s)")
    if problems:
        print("\n".join(problems), file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
