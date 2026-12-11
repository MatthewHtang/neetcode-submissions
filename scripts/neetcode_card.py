"""Generate neetcode.svg: a progress card for a NeetCode GitHub Sync repo.

Layout follows NeetCode's sync format:
    <topic folder>/<problem-id>/submission-N.<ext>

Each solved problem becomes one green square under its topic.
The colors match the Deep-ML coverage card (light and dark mode).
Standard library only. Run from the repo root:  python scripts/neetcode_card.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(".")
OUT = ROOT / "neetcode.svg"
SKIP = {"scripts", "docs"}

WIDTH = 880
PAD = 20
CELL = 7
GAP = 2
STEP = CELL + GAP
PER_ROW = (WIDTH - 2 * PAD + GAP) // STEP
FONT = 'font-family="ui-monospace,monospace"'


def collect():
    topics = []
    for topic in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        if topic.name.startswith(".") or topic.name in SKIP:
            continue
        problems = [
            d for d in topic.iterdir()
            if d.is_dir() and any(f.name.startswith("submission-") for f in d.iterdir())
        ]
        if problems:
            subs = sum(
                1 for d in problems for f in d.iterdir() if f.name.startswith("submission-")
            )
            topics.append((topic.name, len(problems), subs))
    topics.sort(key=lambda t: (-t[1], t[0]))
    return topics


def build(topics):
    out = []
    y = 24
    for name, solved, _ in topics:
        out.append(f'<text x="{PAD}" y="{y}" class="tx" font-size="11" {FONT}>{escape(name)}</text>')
        out.append(
            f'<text x="{WIDTH - PAD}" y="{y}" class="dim" font-size="11" text-anchor="end" {FONT}>'
            f"{solved} solved</text>"
        )
        y += 8
        for i in range(solved):
            x = PAD + (i % PER_ROW) * STEP
            ry = y + (i // PER_ROW) * STEP
            out.append(f'<rect x="{x}" y="{ry}" width="{CELL}" height="{CELL}" rx="1.5" class="e"/>')
        rows = (solved + PER_ROW - 1) // PER_ROW
        y += rows * STEP + 22

    total = sum(t[1] for t in topics)
    subs = sum(t[2] for t in topics)
    if not topics:
        out.append(f'<text x="{PAD}" y="{y}" class="dim" font-size="11" {FONT}>No problems synced yet</text>')
        y += 22
    word = "problem" if total == 1 else "problems"
    footer = f"{total} {word} solved on NeetCode  ·  {subs} submissions"
    out.append(f'<text x="{PAD}" y="{y}" class="dim" font-size="10.5" {FONT}>{footer}</text>')
    height = y + 9

    head = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="NeetCode progress: {total} {word} solved">
<style>
  .bg{{fill:#ffffff}}.tx{{fill:#18181b}}.dim{{fill:#71717a}}.e{{fill:#15a349}}
  @media (prefers-color-scheme:dark){{
    .bg{{fill:#0b0b0d}}.tx{{fill:#fafafa}}.dim{{fill:#8b8b95}}.e{{fill:#34d27b}}
  }}
</style>
<rect width="{WIDTH}" height="{height}" class="bg"/>"""
    return head + "\n" + "\n".join(out) + "\n</svg>\n"


if __name__ == "__main__":
    OUT.write_text(build(collect()), encoding="utf-8")
    print(f"Wrote {OUT}")
