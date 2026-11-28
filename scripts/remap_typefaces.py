# -*- coding: utf-8 -*-
"""Rename font typefaces inside a copy of a .pptx without touching anything else.

Some Design Diversity templates name fonts the way their author's own build
pipeline renamed them. The official font files answer to different names on
Windows. This script writes a copy whose typeface names match the official
fonts, so the design renders as intended with unmodified fonts.

usage:
  python scripts/remap_typefaces.py in.pptx out.pptx
  python scripts/remap_typefaces.py in.pptx out.pptx --map "Old Name=New Name" [--map ...]

The input is never modified. Output must be a different path, and must not be
inside assets/design-library (those templates stay byte-identical to upstream).
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

# Template name -> name the official font answers to (checked on Windows 11 GDI, 2026-11-28).
DEFAULT_MAP = {
    "Nanum Pen": "Nanum Pen Script",                     # Naver 나눔손글씨 펜
    "Bodoni Moda": "Bodoni Moda 11pt",                   # Google Fonts variable, default optical size
    "Nunito Sans": "Nunito Sans Normal",                 # Google Fonts variable, default width
    "Nunito Sans SemiBold": "Nunito Sans Normal SemiBold",
}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--map", action="append", default=[], metavar="OLD=NEW")
    args = ap.parse_args()

    src, dst = Path(args.src).resolve(), Path(args.dst).resolve()
    if src == dst:
        sys.exit("output must differ from input")
    if "assets/design-library" in dst.as_posix():
        sys.exit("do not write into assets/design-library; build in the project folder")

    mapping = dict(DEFAULT_MAP)
    for pair in args.map:
        old, sep, new = pair.partition("=")
        if not sep or not old or not new:
            sys.exit(f"bad --map value: {pair!r}")
        mapping[old] = new

    pattern = re.compile(r'typeface="(' + "|".join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)) + r')"')
    counts = {}

    def swap(m):
        counts[m.group(1)] = counts.get(m.group(1), 0) + 1
        return f'typeface="{mapping[m.group(1)]}"'

    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w") as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("ppt/") and item.filename.endswith(".xml"):
                text = data.decode("utf-8")
                new_text = pattern.sub(swap, text)
                if new_text != text:
                    data = new_text.encode("utf-8")
            zout.writestr(item, data, compress_type=item.compress_type)

    if counts:
        for old, n in sorted(counts.items()):
            print(f"{old} -> {mapping[old]}: {n}")
    else:
        print("no typeface needed renaming")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
