# -*- coding: utf-8 -*-
"""Fetch the Design Diversity `template.pptx` files that this repository does not carry.

The specs, tokens, and metadata of the 60 packs are in
references/design-library/design-diversity/. The native templates are not committed
here; this script downloads them from the original repository at the pinned commit
and checks each file against templates.sha256.

Source: https://github.com/epoko77-ai/design-diversity (Design Diversity contributors, MIT)

usage:
  python scripts/fetch_design_diversity_templates.py            # fetch what is missing
  python scripts/fetch_design_diversity_templates.py --check    # verify local files only, no network
  python scripts/fetch_design_diversity_templates.py <slug> ... # only these packs
"""
import argparse
import hashlib
import sys
import urllib.request
from pathlib import Path

COMMIT = "a9c6336c5a79b404863e7511a9a40e460b793264"
RAW = "https://raw.githubusercontent.com/epoko77-ai/design-diversity/{commit}/design-packs/{slug}/template.pptx"

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "references" / "design-library" / "design-diversity" / "templates.sha256"
DEST = ROOT / "assets" / "design-library" / "design-diversity"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--check", action="store_true", help="verify local files only")
    ap.add_argument("--dest", type=Path, default=DEST, help="target folder (default: assets/design-library/design-diversity)")
    args = ap.parse_args()

    expected = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, slug = line.split()
            expected[slug] = digest
    slugs = args.slugs or sorted(expected)
    unknown = [s for s in slugs if s not in expected]
    if unknown:
        sys.exit(f"unknown pack: {', '.join(unknown)}")

    ok = fetched = bad = missing = 0
    for slug in slugs:
        target = args.dest / slug / "template.pptx"
        if target.exists():
            if sha256(target) == expected[slug]:
                ok += 1
            else:
                bad += 1
                print(f"MISMATCH {slug}: local file differs from the pinned original (left untouched)")
            continue
        if args.check:
            missing += 1
            print(f"missing  {slug}")
            continue
        url = RAW.format(commit=COMMIT, slug=slug)
        req = urllib.request.Request(url, headers={"User-Agent": "template-fetch/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        if hashlib.sha256(data).hexdigest() != expected[slug]:
            bad += 1
            print(f"MISMATCH {slug}: download does not match templates.sha256 (not saved)")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        fetched += 1
        print(f"fetched  {slug}")

    print(f"ok {ok} · fetched {fetched} · missing {missing} · mismatch {bad} (of {len(slugs)})")
    return 1 if (bad or missing) else 0


if __name__ == "__main__":
    raise SystemExit(main())
