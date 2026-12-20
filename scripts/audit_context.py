"""Static inventory for maintainer review. No token estimates or retrieval exemptions."""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODAL = re.compile(r"\b(?:MUST|SHOULD|MAY|SHALL|NEVER|REQUIRED)\b")


def inventory(path):
    raw = path.read_bytes()
    sections = []
    clauses = []
    fence = None
    depth = 1 if path.name == "ADP.md" else 2
    for n,line in enumerate(raw.decode().splitlines(keepends=True),1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})",line)
        if marker:
            if not fence:
                fence = marker[1]
            elif marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = None
        if not sections or (not fence and line.startswith("#"*depth+" ")):
            sections.append(dict(title=line.strip(),start=n,bytes=0,modal_lines=0))
        owner = sections[-1]
        owner["bytes"] += len(line.encode())
        owner["end"] = n
        if MODAL.search(line):
            owner["modal_lines"] += 1
        if line.strip():
            clauses.append(dict(line=n,owner=owner["title"],text=line.strip(),
                                modal=bool(MODAL.search(line)),fenced=bool(fence)))
    assert sum(s["bytes"] for s in sections) == len(raw)
    if depth == 1:
        assert [int(m[1]) for s in sections if (m:=re.match(r"# (\d+)\.",s["title"]))] == list(range(86))
    return dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),
                sections=sections,clauses=clauses)


def overlaps(doc):
    """Flag cross-section lexical overlap for review, never automatic deletion."""
    lines = []
    for row in doc["clauses"]:
        words = set(re.findall(r"[a-z0-9]+", row["text"].lower()))
        if len(words) >= 8 and not row["fenced"]:
            lines.append((row, words))
    candidates = []
    for i, (left, a) in enumerate(lines):
        for right, b in lines[i+1:]:
            if left["owner"] == right["owner"]:
                continue
            similarity = len(a & b) / len(a | b)
            if similarity >= 1 / 3:
                candidates.append([left["line"], right["line"], round(similarity, 3)])
    return candidates


def audit():
    docs = {name:inventory(ROOT/name) for name in ("ADP.md","ADP.min.md")}
    for doc in docs.values():
        doc["review_pairs"] = overlaps(doc)
    occurrences = collections.defaultdict(list)
    for name,doc in docs.items():
        for row in doc["clauses"]:
            text = row["text"]
            if len(text) >= 60 and not text.startswith("#"):
                occurrences[text].append([name,row["line"]])
    return {"documents":docs,"exact_repeats":[dict(text=k,locations=v)
            for k,v in occurrences.items() if len(v)>1]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    args = parser.parse_args()
    data = audit()
    if not args.full:
        for doc in data["documents"].values():
            del doc["clauses"]
    print(json.dumps(data,indent=2,ensure_ascii=False))
