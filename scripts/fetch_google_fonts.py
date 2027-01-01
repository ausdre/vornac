#!/usr/bin/env python3
"""Self-host the brand webfonts.

vornac.com must not open a connection to Google before the visitor has
consented (§ 25 TDDDG / GDPR — the LG München "Google Fonts" line of cases),
so the two brand families are served from our own origin instead of
fonts.googleapis.com / fonts.gstatic.com.

This script regenerates that local copy:

  1. asks the Google Fonts css2 API for the exact family/weight spec below,
     with a modern Chrome UA so we get woff2 back,
  2. keeps only the `latin` and `latin-ext` subsets (the site ships EN + DE;
     cyrillic / greek / vietnamese would be dead weight),
  3. downloads every .woff2 into fonts/ and rewrites the @font-face `src`
     to the local /fonts/… path,
  4. writes the result to fonts/fonts.css, which partials/head-fonts.njk
     links.

Google serves a variable family (Archivo) as ONE file per subset and lists it
once per requested weight. Written out as it comes, that is six @font-face
rules with six local copies of the same bytes, and a browser downloads a copy
for every weight a page uses (five of them on the homepage, 175 KB for
nothing, until 2026-12-30). Rules that point at the same remote file are
therefore merged into one rule with a weight range (`font-weight: 400 900`)
and one local file, named after the range.

A changed set of files means new file names in partials/head-fonts.njk (the
two preloads): fonts are cached for a year as immutable (vercel.json).

Run it again only when the type stack changes:

    python3 scripts/fetch_google_fonts.py
"""

from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse
import urllib.request

# Same spec that used to sit in the <link> in src/_includes/partials/head-fonts.njk.
FAMILIES = [
    "Archivo:ital,wght@0,400;0,500;0,600;0,700;0,800;0,900;1,900",
    "Saira+Condensed:wght@500;600;700;800;900",
]
SUBSETS = {"latin", "latin-ext"}

# woff2 is only served to a UA that is known to support it.
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "fonts"

BLOCK_RE = re.compile(
    r"/\*\s*(?P<subset>[a-z-]+)\s*\*/\s*(?P<block>@font-face\s*\{[^}]*\})",
    re.IGNORECASE,
)
SRC_RE = re.compile(r"url\((?P<url>https://fonts\.gstatic\.com/[^)]+)\)")
PROP_RE = lambda name: re.compile(rf"{name}\s*:\s*(?P<value>[^;]+);", re.IGNORECASE)


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def prop(block: str, name: str) -> str:
    match = PROP_RE(name).search(block)
    return match.group("value").strip().strip("'\"") if match else ""


def local_name(block: str, subset: str, url: str) -> str:
    family = prop(block, "font-family").lower().replace(" ", "-")
    weight = (prop(block, "font-weight") or "400").replace(" ", "-")
    style = prop(block, "font-style") or "normal"
    suffix = "" if style == "normal" else f"-{style}"
    extension = pathlib.Path(urllib.parse.urlparse(url).path).suffix or ".woff2"
    return f"{family}-{weight}{suffix}-{subset}{extension}"


def main() -> int:
    css_url = (
        "https://fonts.googleapis.com/css2?"
        + "&".join(f"family={family}" for family in FAMILIES)
        + "&display=swap"
    )
    print(f"→ {css_url}")
    remote_css = fetch(css_url).decode("utf-8")

    OUT_DIR.mkdir(exist_ok=True)
    for stale in OUT_DIR.glob("*.woff2"):
        stale.unlink()

    # One entry per remote file, in the order of the response. A file that
    # is listed for several weights collects them.
    files: dict[tuple[str, str], dict] = {}
    for match in BLOCK_RE.finditer(remote_css):
        subset = match.group("subset")
        if subset not in SUBSETS:
            continue
        block = match.group("block")
        src = SRC_RE.search(block)
        if not src:
            continue
        remote_url = src.group("url")
        entry = files.setdefault(
            (subset, remote_url),
            {"subset": subset, "url": remote_url, "block": block, "weights": []},
        )
        entry["weights"].append(int(prop(block, "font-weight") or "400"))

    faces: list[str] = []
    for entry in files.values():
        subset, remote_url, block = entry["subset"], entry["url"], entry["block"]
        low, high = min(entry["weights"]), max(entry["weights"])
        if low != high:
            # A variable file: one rule for the whole range.
            block = PROP_RE("font-weight").sub(f"font-weight: {low} {high};", block, count=1)
        filename = local_name(block, subset, remote_url)
        (OUT_DIR / filename).write_bytes(fetch(remote_url))
        print(f"  ✓ {filename}")

        faces.append(
            f"/* {subset} */\n"
            + block.replace(f"url({remote_url})", f"url(/fonts/{filename})")
        )

    if not faces:
        print("no @font-face blocks matched — did the css2 response change?", file=sys.stderr)
        return 1

    header = (
        "/* Self-hosted brand webfonts — DO NOT EDIT BY HAND.\n"
        "   Generated by scripts/fetch_google_fonts.py; see that file for why\n"
        "   these are served from our own origin instead of fonts.gstatic.com. */\n\n"
    )
    (OUT_DIR / "fonts.css").write_text(header + "\n\n".join(faces) + "\n")
    print(f"\n{len(faces)} faces → fonts/fonts.css")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
