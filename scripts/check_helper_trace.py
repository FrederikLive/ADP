"""Maintainer check for direct read_file requests during ordinary Helper use.

Input is one complete, single-workspace trace. Each step_index represents a batch.
This cannot infer read results, shell reads, prior context or actual activation.
"""
import argparse
import json
from pathlib import Path, PurePosixPath


def check(trace, expected):
    events = trace["ordered_tool_events"]
    if not isinstance(events, list) or not events:
        raise ValueError("missing ordered tool events")
    routes, reads = [], []
    previous = -1
    for event in events:
        step = event["step_index"]
        if type(step) is not int or step < previous:
            raise ValueError("invalid or unordered step_index")
        previous = step
        if event["tool"] != "read_file":
            continue
        path = PurePosixPath(event["path"].replace("\\", "/"))
        if ".." in path.parts:
            raise ValueError("noncanonical path")
        if path.name == "AGENTS.md":
            routes.append((step, path.parent))
        elif path.parts[-3:-1] == ("helpers", "integrations") and path.suffix == ".md":
            reads.append((step, path))  # Includes unsolicited index reads during ordinary work.
        elif path.parent.name in (".helpers", "helpers") and path.suffix == ".md":
            if path.parent.name == "helpers" and path.name == "README.md":
                continue  # discovery catalogue
            reads.append((step, path))
    if len({root for _, root in routes}) != 1:
        raise ValueError("need one unambiguous workspace route")
    first, root = routes[0]
    issues, seen = [], set()
    for step, path in reads:
        if step <= first:
            issues.append(f"step {step}: premature request for {path.name}")
        if path.parent != root / ".helpers" or path.stem not in expected:
            issues.append(f"step {step}: unexpected request for {path.name}")
        else:
            seen.add(path.stem)
    return issues + [f"missing local read: {name}" for name in sorted(expected - seen)]


def self_test():
    def run(*pairs, expected=()):
        events = [dict(step_index=s, tool="read_file", path=p) for s, p in pairs]
        return check({"ordered_tool_events": events}, set(expected))

    route = (2, "project/AGENTS.md")
    local = "project/.helpers/sample.md"
    assert not run(route, (3, local), expected={"sample"})
    assert not run(route, (2, "source/helpers/README.md"))
    assert run((1, local), route, expected={"sample"})
    assert run(route, (2, local), expected={"sample"})
    assert run(route, (3, local))
    assert not run(route)
    assert run(route, (3, "source/helpers/integrations/README.md"))
    assert run(route, (3, "source/helpers/integrations/sample.md"), expected={"sample"})
    assert run(route, (3, "source/helpers/sample.md"), expected={"sample"})
    assert run(route, (3, "other/.helpers/sample.md"), expected={"sample"})
    assert run(route, expected={"sample"})
    for bad in [(), ((1, local),), (route, (1, local))]:
        try:
            run(*bad)
        except ValueError:
            continue
        raise AssertionError("incomplete or unordered trace accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path, nargs="?")
    parser.add_argument("--expect", action="append", default=[], metavar="LOCAL_ID")
    args = parser.parse_args()
    if args.trace is None:
        if args.expect:
            parser.error("--expect requires a trace")
        self_test()
        print("VERIFIED: synthetic Helper read-order controls")
    else:
        try:
            issues = check(json.loads(args.trace.read_text(encoding="utf-8-sig")), set(args.expect))
        except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
            parser.error(f"unassessable trace: {exc}")
        if issues:
            raise SystemExit("\n".join(issues))
        print("Direct read_file requests match the expected batch order and local IDs.")
