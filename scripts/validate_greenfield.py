#!/usr/bin/env python3
"""Maintainer-only section-index/template regression checks. No target-project task."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- ADP-SECTION-INDEX:START -->"
END = "<!-- ADP-SECTION-INDEX:END -->"


def headings(text):
    fence = None
    numbered, named = [], []
    for line_number, line in enumerate(text.splitlines(), 1):
        m = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", line)
        if m:
            marker, tail = m.groups()
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not tail.strip():
                fence = None
            continue
        if fence is not None:
            continue
        match = re.match(r"^# (\d+)\. (.+)$", line)
        if match:
            numbered.append((int(match[1]), line_number))
        elif line.startswith("# ") and line != "# ADP.md":
            named.append((line[2:], line_number))
    return numbered, named


def render_index(text):
    numbered, named = headings(text)
    assert [n for n, _ in numbered] == list(range(86)), "stable numbered section sequence changed"
    rows = []
    for offset in range(0, len(numbered), 10):
        group = numbered[offset:offset + 10]
        rows.append(f"- §{group[0][0]}–{group[-1][0]} (section:start line): "
                    + " · ".join(f"{n}:{line}" for n, line in group))
    rows.extend(f"- {title} — line {line}" for title, line in named)
    return "\n".join(rows)


def replace_index(text, body):
    assert text.count(START) == text.count(END) == 1, "invalid index markers"
    prefix, rest = text.split(START, 1)
    _, suffix = rest.split(END, 1)
    return prefix + START + "\n" + body + "\n" + END + suffix


def regenerate(text):
    for _ in range(4):
        candidate = replace_index(text, render_index(text))
        if candidate == text:
            return candidate
        text = candidate
    raise AssertionError("index did not converge")


def main():
    path = ROOT / "ADP.md"
    full = path.read_text(encoding="utf-8")
    if sys.argv[1:] == ["--write-index"]:
        # Maintainer opt-in only. Preserve LF protocol distribution.
        path.write_bytes(regenerate(full).encode("utf-8"))
        return
    assert not sys.argv[1:], "unknown option"
    assert headings("# 1. Real\n" + chr(96)*3 + "md\n# 2. Example\n" + chr(96)*3 + "\n# Named\n") == ([(1, 1)], [("Named", 5)])
    assert regenerate(full) == full, "stale index: run python scripts/validate_greenfield.py --write-index"
    assert full.count("\n# Continuity\n") == 1, "duplicate embedded continuity template"
    block = full.split("# Template — " + chr(96) + "docs/CONTINUITY.md" + chr(96) + "\n", 1)[1]
    embedded = block.split(chr(96)*3 + "md\n", 1)[1].split("\n" + chr(96)*3, 1)[0].strip()
    standalone = (ROOT / "templates/CONTINUITY.md.template").read_text(encoding="utf-8").split("# Continuity", 1)[1]
    assert embedded == ("# Continuity" + standalone).strip(), "continuity convenience template drift"
    assert all(f"- {state}:" in embedded for state in ("VERIFIED", "FAILED", "NOT RUN", "NOT AVAILABLE"))
    assert "Commit authorization and source:" in embedded and "HEAD (SHA or unborn)" in embedded
    for name in ("ADP.md", "ADP.min.md", "docs/HELPERS.md", "docs/USING_ADP.md", "docs/UPDATING_ADP.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        for term in ("formatter", "line-ending", "clean/smudge", "immutable", "reverify"):
            assert term in text.lower(), f"{name}: missing provenance guard {term}"
    for name in ("ADP.md", "ADP.min.md", "docs/USING_ADP.md"):
        text = (ROOT / name).read_text(encoding="utf-8").lower()
        assert "pinned remote reference" in text and "pinned git submodule" in text and "offline" in text
    assert "authoritative bootstrap lifecycle" in full
    for n in (49, 50, 84):
        part = full.split(f"# {n}. ", 1)[1].split("\n# ", 1)[0]
        assert "§4" in part, f"bootstrap routing drift: {n}"
    icp = (ROOT / "helpers/idea-capture.md").read_text(encoding="utf-8")
    assert "candidate / accepted / deferred / rejected" in icp
    print("VERIFIED: generated index, stable IDs, one continuity template, adoption/provenance and bootstrap/ICP anchors (structural only)")


if __name__ == "__main__":
    main()
