"""Pure fixture oracle for the documented Helper lifecycle. No installer or file writes."""
from dataclasses import dataclass
from validate_helpers import ID, parse, version_tuple


@dataclass(frozen=True)
class Copy:
    content: bytes
    pin: str
    source_dir: str = "helpers"

    def metadata(self, name, core):
        return parse(self.content.decode("utf-8"), name, core)

    def route(self, name, core):
        data = self.metadata(name, core)
        return (f"- {name} | .helpers/{name}.md | {data['version']} | "
                f"{data['activation']}: {data['read_when']} | "
                f"FrederikLive/ADP@{self.pin}:{self.source_dir}/{name}.md\n").encode()


def selection(choices, interactive, previous=None):
    """None means one decision still pending, () is an explicit Core-only choice."""
    if previous is not None:
        return previous
    if choices is None:
        return None if interactive else ()
    return tuple(dict.fromkeys(choices))


def predict(files, approved, targets, core, action, names=()):
    """Predict canonical fixture bytes for trusted synthetic sources already approved.

    files maps relative names to bytes. None represents unsafe or unreadable content.
    approved maps IDs to original pinned copies. No source resolution or I/O.
    """
    if action not in {"install", "update", "update-all", "reinstall", "remove", "audit"}:
        raise ValueError("unknown fixture action")
    result, states = files.copy(), {}
    if action == "update-all":
        names = sorted(set(approved) | {p[9:-3] for p in files
                                       if p.startswith(".helpers/") and p.endswith(".md")})
    for name in dict.fromkeys(names):
        if not ID.fullmatch(name):
            raise ValueError("invalid fixture ID")
        path = f".helpers/{name}.md"
        router = result.get("AGENTS.md")
        old, new = approved.get(name), targets.get(name)
        states[name] = "skip"
        if not router or ".helpers" in files or (path in files and files[path] is None):
            continue
        routes = [line for line in router.splitlines(keepends=True)
                  if line.startswith(f"- {name} |".encode()) or path.encode() in line]
        if action == "install" and path not in files and not routes and not old:
            if new and router.endswith(b"\n"):
                try:
                    route = new.route(name, core)
                except ValueError:
                    continue
                result[path] = new.content
                result["AGENTS.md"] += route
                states[name] = "installed"
            continue
        if not old:
            continue
        try:
            original = old.route(name, core)
        except ValueError:
            continue
        if routes != [original] or (path in files and files[path] != old.content):
            continue
        if action == "remove":
            result.pop(path, None)
            result["AGENTS.md"] = router.replace(original, b"")
            states[name] = "removed"
        elif action == "reinstall" and path not in files:
            result[path] = old.content
            states[name] = "restored"
        elif path not in files:
            continue
        elif action in {"update", "update-all"}:
            if not new:
                continue
            try:
                target = new.metadata(name, core)
            except ValueError:
                continue
            if version_tuple(target["version"]) <= version_tuple(old.metadata(name, core)["version"]):
                states[name] = "unchanged" if new == old else "skip"
                continue
            result[path] = new.content
            result["AGENTS.md"] = router.replace(original, new.route(name, core))
            states[name] = "updated"
        elif action != "install" or new == old:
            states[name] = "unchanged"
    return result, states
