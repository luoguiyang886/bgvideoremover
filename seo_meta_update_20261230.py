#!/usr/bin/env python3
"""Apply the 2026-12-30 title/description updates to the deployed site bundle."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
updates = {
    "index.html": {
        "Remove Background From Video Free – BG Remover Video":
            "BG Remove Video Free – Video Background Remover Online",
        "Remove the background from your video free — in your browser. No upload, no signup, no watermark. Export a transparent WebM or a clip with a new background.":
            "Remove video background online free — MP4, MOV or WebM, in your browser. No upload, no signup, no watermark. Export transparent WebM or a new background.",
    },
    "green-screen-remover/index.html": {
        "Green Screen Removal – Free Online Tool | BG Remover Video":
            "Remove Green Screen From Video Free – Green Screen Remover",
        "Remove a green screen from video in your browser — free, no upload, no watermark. Pick the key colour, suppress green spill and export a transparent WebM.":
            "Free green screen remover in your browser: remove a green screen from video online, cut green spill and export a transparent WebM — no upload, no watermark.",
    },
}

for rel, pairs in updates.items():
    path = root / rel
    text = path.read_text(encoding="utf-8")
    for old, new in pairs.items():
        if old in text:
            text = text.replace(old, new)
        elif new not in text:
            raise SystemExit(f"Missing expected meta in {rel}: {old[:60]}")
    path.write_text(text, encoding="utf-8")
    print(f"Updated {rel}")

sitemap = root / "sitemap.xml"
if sitemap.exists():
    sm = sitemap.read_text(encoding="utf-8")
    for loc in ("https://bgvideoremover.com/", "https://bgvideoremover.com/green-screen-remover/"):
        old = f"<loc>{loc}</loc><lastmod>2026-12-27</lastmod>"
        new = f"<loc>{loc}</loc><lastmod>2026-12-30</lastmod>"
        if old in sm:
            sm = sm.replace(old, new)
        elif new not in sm:
            raise SystemExit(f"Missing expected sitemap entry: {loc}")
    sitemap.write_text(sm, encoding="utf-8")
    print("Updated sitemap.xml lastmod for changed pages")
