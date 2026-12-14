#!/usr/bin/env python3
"""Structural checks for official ADP Helpers; no network or project execution."""
import re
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

def main():
    core = (ROOT / "VERSION").read_text().strip()
    folder = ROOT / "helpers"
    assert folder.is_dir() and not folder.is_symlink()
    catalogue = (folder / "README.md").read_text()
    files = sorted(p for p in folder.glob("*.md") if p.name != "README.md")
    assert files, "empty official catalogue"
    seen = set()
    for path in files:
        assert path.is_file() and not path.is_symlink()
        body = path.read_text(encoding="utf-8")
        data = parse(body, path.stem, core)
        assert data["id"] not in seen
        seen.add(data["id"])
        row = f'| [{data["name"]}]({path.name}) | {data["id"]} | {data["category"]} | {data["version"]} | {data["activation"]} | {data["description"]} |'
        assert catalogue.count(row) == 1, f"catalogue mismatch: {path.name}"
        assert "ADP Core" in body and "Authority and verification" in body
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
    example = files[0].read_text()
    stem = files[0].stem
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
    print(f"VERIFIED: {len(seen)} official Helpers; catalogue and Core routes; 12 negative cases (structural only)")

if __name__ == "__main__":
    main()
