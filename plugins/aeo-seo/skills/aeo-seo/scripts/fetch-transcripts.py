"""Fetch the four AEO video transcripts and save them under references/transcripts/.

Usage:
    python3 scripts/fetch-transcripts.py

Creates a virtualenv at ~/.local/share/aeo-seo-venv on first run and installs
youtube-transcript-api into it. No accounts, no logins, public captions only.
Video IDs are the four videos from the @abdullahanalytics reel of 16 Dec 2026.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

VIDEOS = {
    "uza9GX0E2mw": "01-ahrefs-aeo-sam-oh",
    "7DRO4rEIHDk": "02-surfer-seo-30day",
    "eaVpWC3rxbQ": "03-charles-floate-entity-seo",
    "hcFBXUzCfUk": "04-julian-goldie-chatgpt-rank",
}

VENV = Path.home() / ".local" / "share" / "aeo-seo-venv"
OUT = Path(__file__).resolve().parent.parent / "references" / "transcripts"


def ensure_api():
    site = VENV / "lib"
    pkgs = list(site.glob("python*/site-packages/youtube_transcript_api"))
    if pkgs:
        sys.path.insert(0, str(pkgs[0].parent))
        return
    subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
    pip = VENV / "bin" / "pip"
    subprocess.run([str(pip), "install", "-q", "youtube-transcript-api"], check=True)
    pkgs = list(site.glob("python*/site-packages/youtube_transcript_api"))
    sys.path.insert(0, str(pkgs[0].parent))


def main():
    ensure_api()
    from youtube_transcript_api import YouTubeTranscriptApi

    OUT.mkdir(parents=True, exist_ok=True)
    api = YouTubeTranscriptApi()
    for vid, slug in VIDEOS.items():
        try:
            t = api.fetch(vid, languages=["en"])
            text = "\n".join(f"[{s.start:.1f}] {s.text}" for s in t.snippets)
            (OUT / f"{slug}.txt").write_text(text)
            print(f"{slug}: OK {len(t.snippets)} segments, {len(text)} chars")
        except Exception as e:  # noqa: BLE001 - report and continue with the rest
            print(f"{slug}: FAILED {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
