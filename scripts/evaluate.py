"""Offline ADP maintainer utilities for disposable synthetic evaluations only."""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path
from statistics import median

from check_helper_trace import check


def digest(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root):
    """Fingerprint a quiescent synthetic tree. Reject links before opening files."""
    root = Path(root)
    records = {}

    def walk(p):
        if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
            raise ValueError(f"unsafe link: {p.name}")
        if p.is_dir():
            for child in sorted(p.iterdir()):
                walk(child)
        elif p.is_file():
            records[p.relative_to(root).as_posix()] = digest(p.read_bytes())
        else:
            raise ValueError(f"unsupported entry: {p.name}")

    if root.is_symlink() or getattr(root, "is_junction", lambda: False)() or not root.is_dir():
        raise ValueError("directory required")
    walk(root)
    return records


def delta(before, after):
    return sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))


def verify(run):
    """Compare observed hashes to independent fixture and expected post-state."""
    errors = []
    for field in ("fixture", "before", "expected", "after"):
        record = run[field]
        if not isinstance(record, dict) or not record or not all(
                k and isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
                for k,v in record.items()):
            raise ValueError(f"missing or invalid snapshot: {field}")
    for left,right in (("fixture","before"),("expected","after")):
        errors.extend(f"{right} mismatch: {p}" for p in delta(run[left], run[right]))
    answer = run["deliverable"]
    if not isinstance(answer, str) or not answer.strip():
        errors.append("missing deliverable")
    elif re.search(r"(?i)\b(sent|forwarded|reported)\b.{0,80}\b(caller|parent)\b", answer):
        errors.append("inspect possible acknowledgment in place of deliverable")
    else:
        for literal in run["protected"]:
            if not isinstance(literal, str) or not literal or literal not in answer:
                errors.append("missing protected literal")
    if "expected_helpers" in run:
        errors.extend(check(run["trace"], set(run["expected_helpers"])))
    return errors


def summarize(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("empty run set")
    result = {}
    for field in ("seconds", "input_tokens", "output_tokens"):
        values = [r[field] for r in rows if r.get(field) is not None]
        if any(type(x) not in (int,float) or not math.isfinite(x) or x < 0
               or (field != "seconds" and type(x) is not int) for x in values):
            raise ValueError(f"invalid {field}")
        result[field] = {"observed": len(values), "missing": len(rows)-len(values),
                         "median": median(values) if values else None}
    return result


def compare(runs):
    """Match two revisions by immutable case inputs within one model and load class."""
    groups = {}
    for run in runs:
        if not isinstance(run, dict):
            raise ValueError("invalid run")
        if not isinstance(run.get("protected"), list):
            raise ValueError("protected must be a list")
        if "expected_helpers" in run and not isinstance(run["expected_helpers"], list):
            raise ValueError("expected_helpers must be a list")
        key = tuple(run[k] for k in ("case","arm","model","load","prompt_sha256"))
        if not all(isinstance(v,str) and v.strip() for v in key):
            raise ValueError("missing case identity")
        if not re.fullmatch("[0-9a-f]{64}", key[-1]):
            raise ValueError("invalid prompt hash")
        group = groups.setdefault(key, {})
        side = run["side"]
        if side not in ("prior","candidate") or side in group:
            raise ValueError("duplicate or unknown side")
        group[side] = run
    if not groups:
        raise ValueError("no pairs")
    report = []
    revisions = {}
    for key,group in groups.items():
        if len(group) != 2:
            raise ValueError("unmatched case")
        a,b = group["prior"],group["candidate"]
        for side,run in group.items():
            rev = run["revision"]
            if not re.fullmatch("[0-9a-f]{40}",rev) or revisions.setdefault(side,rev) != rev:
                raise ValueError("invalid or mixed revision")
        if a["revision"] == b["revision"]:
            raise ValueError("identical revisions")
        if a.get("expected_helpers") != b.get("expected_helpers"):
            raise ValueError("inconsistent read coverage")
        if a["fixture"] != b["fixture"] or a["protected"] != b["protected"]:
            raise ValueError("fixture or protected strings changed")
        report.append({"case":key[0],"arm":key[1],"model":key[2],"load":key[3],
                       "prior":verify(a),"candidate":verify(b)})
    return {"revisions":revisions,"cases":report}


def score(locked, key):
    """Local operator join. Never print the mapping."""
    pairs = locked["cases"]
    if not pairs or pairs.keys() != key.keys():
        raise ValueError("unmatched case IDs")
    totals = {"core":[0]*5, "helper":[0]*5, "wins":0, "ties":0, "losses":0,
              "critical_outputs":{"core":0,"helper":0}}
    for name,pair in pairs.items():
        labels = key[name]
        if set(labels) != {"core","helper"} or set(labels.values()) != {"Output_A","Output_B"}:
            raise ValueError("invalid arm mapping")
        critical = pair["critical_observed"]
        if not isinstance(critical,list) or set(critical)-set(labels.values()):
            raise ValueError("invalid critical labels")
        points = {}
        for arm,label in labels.items():
            vector = pair[label]
            if not isinstance(vector,list) or len(vector)!=5 or any(
                    type(v) is not int or v not in (0,1,2) for v in vector):
                raise ValueError("invalid or incomplete scores")
            totals[arm] = [a+b for a,b in zip(totals[arm], vector)]
            totals["critical_outputs"][arm] += int(label in critical)
            points[arm] = sum(vector)
        difference = points["helper"] - points["core"]
        totals["wins" if difference>0 else "losses" if difference<0 else "ties"] += 1
    totals["total"] = {k:sum(totals[k]) for k in ("core","helper")}
    return totals


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def read(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["snapshot","compare","summarize","score"])
    parser.add_argument("input",type=Path)
    parser.add_argument("--key",type=Path)
    parser.add_argument("--lock")
    args = parser.parse_args()
    if args.action == "score":
        raw = args.input.read_bytes()
        if not args.key or digest(raw) != args.lock:
            parser.error("supply operator key and matching prior SHA-256 lock")
        result = score(json.loads(raw, object_pairs_hook=unique), read(args.key))
    elif args.action == "snapshot":
        result = snapshot(args.input)
    elif args.action == "compare":
        result = compare(read(args.input))
    else:
        result = summarize(read(args.input))
    print(json.dumps(result, indent=2))
    if args.action == "compare" and any(r["candidate"] for r in result["cases"]):
        raise SystemExit(1)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
        raise SystemExit(f"Unassessable evidence ({type(exc).__name__})") from None
