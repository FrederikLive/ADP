#!/usr/bin/env python3
"""Structural checks for official ADP Helpers; no network or project execution."""
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"id", "name", "version", "category", "description", "requires_adp", "activation", "read_when", "source"}
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
RANGE = re.compile(r'">=(' + VERSION + r') <(' + VERSION + r')"')
SOURCE = "https://github.com/FrederikLive/ADP"

def version_tuple(s):
    if not re.fullmatch(VERSION, s):
        raise ValueError("invalid version")
    return tuple(map(int, s.split(".")))

def parse(text, stem, core):
    if len(text.encode("utf-8")) > 128 * 1024:
        raise ValueError("oversized Helper")
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing header")
    try:
        end = lines.index("---", 1, min(len(lines), 32))
    except ValueError:
        raise ValueError("unclosed or oversized header")
    fields = {}
    for line in lines[1:end]:
        key, sep, value = line.partition(": ")
        if not sep or key not in FIELDS or key in fields or not value.strip() or len(value) > 512:
            raise ValueError("invalid or duplicate field")
        if value[0] in "&*![{>|" or any(ord(c) < 32 for c in value):
            raise ValueError("unsupported metadata syntax")
        fields[key] = value
    if fields.keys() != FIELDS:
        raise ValueError("missing metadata")
    if not ID.fullmatch(fields["id"]) or fields["id"] != stem:
        raise ValueError("identity mismatch")
    version_tuple(fields["version"])
    if fields["category"] not in {"knowledge", "workflow", "integration"}:
        raise ValueError("unknown category")
    if fields["activation"] not in {"on-demand", "applicable"}:
        raise ValueError("unknown activation")
    if fields["source"] != SOURCE:
        raise ValueError("unexpected official source")
    bounds = RANGE.fullmatch(fields["requires_adp"])
    if not bounds or not (version_tuple(bounds[1]) <= version_tuple(core) < version_tuple(bounds[2])):
        raise ValueError("unsupported/incompatible Core range")
    if not any(line.startswith("# ") for line in lines[end+1:]):
        raise ValueError("missing body")
    return fields

def reject(text, stem, core):
    try:
        parse(text, stem, core)
    except ValueError:
        return
    raise AssertionError("invalid Helper accepted")

CATALOGUE_HEADER = "| Helper | ID | Category | Version | Activation | Description |"
CATALOGUE_SEPARATOR = "|---|---|---|---|---|---|"


def catalogue_row(data, filename):
    # The official catalogue has one literal table; metadata must not alter cells.
    values = (data["name"], data["id"], data["category"], data["version"],
              data["activation"], data["description"])
    if any("|" in value for value in values):
        raise ValueError("metadata contains a catalogue cell delimiter")
    return (f"| [{values[0]}]({filename}) | {values[1]} | {values[2]} | "
            f"{values[3]} | {values[4]} | {values[5]} |")


def validate_catalogue(text, expected_rows):
    """Require a bijection between the official Markdown table and real files."""
    lines = text.splitlines()
    header_positions = [i for i, line in enumerate(lines) if line.strip() == CATALOGUE_HEADER]
    if len(header_positions) != 1:
        raise ValueError("missing or duplicate official catalogue header")
    first = header_positions[0]
    end = first + 1
    while end < len(lines) and lines[end].strip():
        end += 1
    table = [line.strip() for line in lines[first:end]]
    if table[:2] != [CATALOGUE_HEADER, CATALOGUE_SEPARATOR]:
        raise ValueError("missing or malformed official catalogue table")
    # Markdown permits rows without a leading pipe. Check the entire contiguous
    # table block, not just lines starting with "|"; reject detached pipe rows.
    if any(line.lstrip().startswith("|") for line in lines[:first] + lines[end:]):
        raise ValueError("unexpected row outside the official catalogue table")
    expected = Counter(expected_rows)
    actual = Counter(table[2:])
    if any(n != 1 for n in expected.values()) or actual != expected:
        missing = list((expected - actual).elements())
        extra = list((actual - expected).elements())
        raise ValueError(f"catalogue/file mismatch; missing={missing}; unexpected={extra}")


def reject_catalogue(text, expected_rows):
    try:
        validate_catalogue(text, expected_rows)
    except ValueError:
        return
    raise AssertionError("invalid catalogue accepted")


def test_catalogue(text, rows):
    first, second = rows[0], rows[min(1, len(rows)-1)]
    phantom = "| [Phantom Helper](idea-capture.md) | phantom-helper | workflow | 1.0.0 | on-demand | Nonexistent helper identity. |"
    mutations = (
        text.replace(first, first + "\n" + phantom, 1),
        text.replace(first, first + "\n" + phantom.lstrip("| "), 1),
        text + "\n" + phantom + "\n",
        text.replace(first, "", 1),
        text.replace(first, first + "\n" + first, 1),
        text.replace(first, re.sub(r"\]\([^)]*\)", "](phantom.md)", first, count=1), 1),
        text.replace(first, first.replace(" | " + first.split(" | ")[1] + " | ", " | phantom-id | ", 1), 1),
        text.replace(first, re.sub(r" \| \d+\.\d+\.\d+ \| ", " | 999.0.0 | ", first, count=1), 1),
        text.replace(first, first[:-1], 1),
        text.replace(second, "\n" + second, 1),
    )
    for mutated in mutations:
        assert mutated != text, "ineffective catalogue fixture"
        reject_catalogue(mutated, rows)
    # Row order is presentation only, not identity.
    validate_catalogue(text, list(reversed(rows)))
    return len(mutations)


def main():
    core = (ROOT / "VERSION").read_text().strip()
    folder = ROOT / "helpers"
    assert folder.is_dir() and not folder.is_symlink()
    catalogue = (folder / "README.md").read_text()
    files = sorted(p for p in folder.glob("*.md") if p.name != "README.md")
    assert files, "empty official catalogue"
    seen = set()
    expected_rows = []
    for path in files:
        assert path.is_file() and not path.is_symlink()
        body = path.read_text(encoding="utf-8")
        data = parse(body, path.stem, core)
        assert data["id"] not in seen
        seen.add(data["id"])
        expected_rows.append(catalogue_row(data, path.name))
        assert "ADP Core" in body and "Authority and verification" in body
    validate_catalogue(catalogue, expected_rows)
    catalogue_cases = test_catalogue(catalogue, expected_rows)
    featured_sets = []
    for path in ("ADP.md", "ADP.min.md"):
        text = (ROOT / path).read_text()
        for anchor in ("Core-only", ".helpers/<id>.md", "noninteractive", "AGENTS.md", "immutable", "on-demand", "helpers/README.md"):
            assert anchor.lower() in text.lower(), f"{path}: missing {anchor}"
        featured = re.findall(r"https://github\.com/FrederikLive/ADP/blob/main/helpers/([a-z0-9-]+)\.md", text)
        assert 1 <= len(set(featured)) <= 6, f"{path}: keep featured list small"
        assert set(featured) <= seen, f"{path}: unknown featured Helper"
        featured_sets.append(set(featured))
    assert featured_sets[0] == featured_sets[1], "featured lists differ"
    for path in ("ADP.md", "templates/AGENTS.md.template"):
        assert "## Installed ADP Helpers (only if selected)" in (ROOT / path).read_text()
    # Pilot regressions: these are structural guards, not behavioral tests.
    full = (ROOT / "ADP.md").read_text()
    mini = (ROOT / "ADP.min.md").read_text()
    guide = (ROOT / "docs/HELPERS.md").read_text()
    for path, body in (("ADP.md", full), ("ADP.min.md", mini), ("HELPERS.md", guide)):
        lower = body.lower()
        for term in ("selection flow", "catalogue browsing", "final", "immutable", "full", "sha", "bytes", "project-specific"):
            assert term in lower, f"{path}: missing pilot safeguard {term}"
    for path, body in (("ADP.md", full), ("ADP.min.md", mini)):
        lower = body.lower()
        for term in ("unlanded work", "unique facts", "uncommitted", "unresolved", "no mandatory archive", "retrieval"):
            assert term in lower, f"{path}: missing snapshot safeguard {term}"
    assert f"**End compact ADP {core}.**" in mini, "stale compact version footer"
    # Check every numbered section/range referenced by the full applicability map exists.
    mapping = full.split("### Applicability map (retrieval aid, not an exemption)", 1)[1].split("During an existing-project migration", 1)[0]
    sections = {int(n) for n in re.findall(r"^# (\d+)\. ", full, re.M)}
    for group in re.findall(r"§{1,2}([\d–, ]+)", mapping):
        for start, end in re.findall(r"(\d+)(?:–(\d+))?", group):
            assert all(i in sections for i in range(int(start), int(end or start) + 1)), "invalid applicability section target"
    for path in ("templates/STATUS.md.template", "templates/CONTINUITY.md.template"):
        assert "ADP §38" in (ROOT / path).read_text(), f"{path}: missing preservation pointer"
    assert "project-specific procedures" in (ROOT / "templates/AGENTS.md.template").read_text()
    print("VERIFIED: first-pilot selection, pinning, routing, applicability, snapshot and footer anchors (structural only)")
    # Action contracts are documentation guards, not executed agent behavior.
    commands = (ROOT / "docs/COMMANDS.md").read_text()
    action_section = commands.split("## Optional ADP Helper management — on demand", 1)[1].split("## Optional Observatory visualization", 1)[0]
    quick = commands.split("## Quick start:", 1)[1].split("## Optional agent assignment", 1)[0]
    assert "Show installed Helpers" in quick and "Show available Helpers" in quick
    readonly = ("Show installed Helpers", "Show available Helpers", "Show all Helpers", "Tell me about ICP", "Recommend Helpers", "Check Helper updates", "Check Helper compatibility", "Audit installed Helpers")
    mutations = ("Install ICP", "Uninstall ICP", "Update ICP", "Update all Helpers", "Reinstall ICP", "Create a custom Helper")
    for action in readonly + mutations + ("Use ICP for this discussion",):
        rows = [line for line in action_section.splitlines() if line.startswith(f'| **"{action}"**')]
        assert len(rows) == 1, f"missing/duplicate Helper Action {action}"
        if action in readonly:
            assert "Read-only" in rows[0].split("|")[-2], f"read-only boundary missing: {action}"
        elif action in mutations:
            assert "modification" in rows[0].split("|")[-2].lower(), f"mutation boundary missing: {action}"
    for body in (full, mini, (ROOT / "templates/AGENTS.md.template").read_text()):
        assert "COMMANDS.md#optional-adp-helper-management--on-demand" in body
    for term in ("locally_modified", "newer_incompatible", "unknown", "no repairs unless requested", "open", "source: local", "not uninstall any companion application", "recorded revision", "no unattended update", "partial write"):
        assert term in guide.lower(), f"missing lifecycle safeguard {term}"
    print("VERIFIED: 15 documented Helper Actions and lifecycle/routing boundaries (structural only)")
    route_rule = "Never prefetch bodies in the same batch as route checks."
    for path in ("ADP.md", "ADP.min.md", "templates/AGENTS.md.template",
                 "examples/TARGET_AGENTS_SNIPPET.md", "docs/COMMANDS.md", "docs/HELPERS.md"):
        assert route_rule in (ROOT / path).read_text(), f"{path}: missing route sequencing"
    assert route_rule in full.split("**Routing:**", 1)[1].split("**Lifecycle:**", 1)[0]
    # Reported local pilot follow-up: guard wording/derived artifacts, not behavior.
    for path, body in (("ADP.md", full), ("ADP.min.md", mini), ("HELPERS.md", guide)):
        lower = body.lower()
        for term in ("ignored scratch", "no-op" if path != "HELPERS.md" else "zero target/source writes",
                     "maintainer scripts", "unknown", "informational", "activate" if path != "ADP.md" else "activation"):
            assert term in lower, f"{path}: missing local evaluation safeguard {term}"
    for path, body in (("ADP.md", full), ("AGENTS template", (ROOT / "templates/AGENTS.md.template").read_text())):
        assert "never borrow another workspace’s baseline" in body, path
        assert "Read-only Helper Actions create no target/source files" in body, path
    oq = (folder / "output-quality.md").read_text()
    for term in ("protected clause", "only defects", "violated contract", "mixed-language register", "character-for-character", "explicit authorized edit",
                 "do not turn it into an audit", "not permission to skip"):
        assert term in oq.lower(), f"Output Quality correction missing: {term}"
    print("VERIFIED: local evaluation follow-up safeguards (structural only)")
    # Design Helpers stay independently selectable. Only explicit research is on-demand.
    design = {
        "design-system": ("workflow", "applicable", "docs/DESIGN.md"),
        "modern-web-guidance": ("integration", "applicable", "No external lookup is required"),
        "ui-ux-review": ("workflow", "applicable", "An audit is read-only"),
        "design-research": ("workflow", "on-demand", "explicit request"),
    }
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    wiki = (ROOT / "wiki/Optional-Helpers.md").read_text(encoding="utf-8")
    regression = {
        "design-system": "mid-edit resize",
        "modern-web-guidance": "Disable the optional enhancement",
        "ui-ux-review": "selected versus filtered",
        "design-research": "starting selection",
    }
    for identity, (category, activation, anchor) in design.items():
        doc = (folder / f"{identity}.md").read_text(encoding="utf-8")
        metadata = parse(doc, identity, core)
        assert (metadata["category"], metadata["activation"]) == (category, activation), identity
        assert regression[identity] in doc, identity
        assert anchor in doc and "ADP Core" in doc, identity
        name = metadata["name"]
        assert f"[{name}](helpers/{identity}.md)" in readme, identity
        assert f"[{name}](../helpers/{identity}.md)" in guide, identity
        assert f"| {name} |" in wiki, identity
    print("VERIFIED: four design Helper contracts and documentation links (structural only)")
    # Fixed synthetic fixture keeps negative tests independent of catalogue order and versions.
    stem = "sample"
    example = """---
id: sample
name: Sample
version: 1.0.0
category: workflow
description: Exercise the metadata parser.
requires_adp: ">=2.9.0 <3.0.0"
activation: applicable
read_when: Explicit parser tests.
source: https://github.com/FrederikLive/ADP
---

# Sample
"""
    parse(example, stem, core)
    reject(example, "wrong-id", core)
    reject(example, stem, "2.8.0")
    reject(example, stem, "3.0.0")
    reject(example.replace("version: 1.0.0", "version: invalid"), stem, core)
    reject(example.replace("version: 1.0.0", "version: 1.0.0\nversion: 2.0.0"), stem, core)
    reject(example.replace("version: 1.0.0", "version: !unsafe"), stem, core)
    reject(example.replace("version: 1.0.0", "unknown: value"), stem, core)
    reject(example.replace(SOURCE, "https://example.invalid"), stem, core)
    reject(example.replace("category: workflow", "category: invalid").replace("category: integration", "category: invalid"), stem, core)
    reject(example.replace("activation: on-demand", "activation: always").replace("activation: applicable", "activation: always"), stem, core)
    reject(example.replace('requires_adp: ">=2.9.0 <3.0.0"', 'requires_adp: "*"' ), stem, core)
    reject(example.replace("---\n", "", 1), stem, core)
    print(f"VERIFIED: {len(seen)} official Helpers; catalogue and Core routes; 12 negative metadata cases + {catalogue_cases} negative catalogue cases (structural only)")

if __name__ == "__main__":
    main()
