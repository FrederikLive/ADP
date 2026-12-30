"""Synthetic reference cases. No agent or project code runs here."""
import re
import unittest
from helper_lifecycle import Copy, predict, selection
from validate_helpers import ROOT

CORE = (ROOT / "VERSION").read_text().strip()
CAT = {p.stem: Copy(p.read_bytes(), "a"*40, p.parent.relative_to(ROOT).as_posix())
       for p in sorted((ROOT / "helpers").rglob("*.md"))
       if p.stem != "README"}
EMPTY = {"AGENTS.md": b"# Rules\nKeep this.\n## Installed ADP Helpers\n",
         "docs/IDEAS.md": b"original", "docs/CONTINUITY.md": b"open gate",
         "docs/STATUS.md": b"blocked", "unrelated": b"user data"}


def installed(copies):
    return predict(EMPTY, {}, copies, CORE, "install", copies)[0]


def newer(copy):
    return Copy(re.sub(rb"(?m)^version: .*", b"version: 99.0.0", copy.content), "b"*40, copy.source_dir)


class Lifecycle(unittest.TestCase):
    def test_bootstrap(self):
        self.assertIsNone(selection(None, True))
        self.assertEqual(selection(None, False), ())
        self.assertEqual(selection([], True), ())
        self.assertEqual(selection(["a", "a", "b"], True), ("a", "b"))
        self.assertEqual(selection(None, True, ("a",)), ("a",))
        self.assertEqual(selection(None, True, ()), ())

    def test_each_official_helper(self):
        for name, copy in CAT.items():
            with self.subTest(helper=name):
                copies = {name: copy}
                path = f".helpers/{name}.md"
                files = installed(copies)
                self.assertEqual(files[path], copy.content)
                self.assertEqual(set(files)-set(EMPTY), {path})
                self.assertEqual(files["AGENTS.md"].count(path.encode()), 1)
                self.assertIn(copy.pin.encode(), files["AGENTS.md"])
                for action in ("install", "audit", "reinstall", "update"):
                    self.assertEqual(predict(files, copies, copies, CORE, action, copies),
                                     (files, {name: "unchanged"}))
                missing = files.copy()
                del missing[path]
                target = {name: newer(copy)}
                self.assertEqual(predict(missing, copies, target, CORE, "reinstall", copies)[0], files)
                for snapshot in (files, missing):
                    self.assertEqual(predict(snapshot, copies, {}, CORE, "remove", copies)[0], EMPTY)
                updated, status = predict(files, copies, target, CORE, "update", copies)
                self.assertEqual(updated, installed(target))
                self.assertEqual(status[name], "updated")

    def test_selected_integration_is_portable_and_independent(self):
        name = "repomix"
        files = installed({name: CAT[name]})
        self.assertEqual(set(files) - set(EMPTY), {".helpers/repomix.md"})
        self.assertIn(b":helpers/integrations/repomix.md", files["AGENTS.md"])
        self.assertNotIn(b"integration-manager", files["AGENTS.md"])
        self.assertNotIn(b"node_modules", files["AGENTS.md"])

    def test_update_all_preserves_exceptions(self):
        a, b, c, d, e = list(CAT)[:5]
        files = installed(CAT)
        files[f".helpers/{b}.md"] += b"local edit"
        files[".helpers/custom.md"] = b"local only"
        files["AGENTS.md"] += CAT[d].route(d, CORE)
        targets = {k:newer(v) for k,v in CAT.items()}
        targets[c] = Copy(targets[c].content.replace(b">=2.9.0", b">=9.0.0"), "c"*40)
        targets[e] = Copy(CAT[e].content+b"changed", "d"*40)
        original = dict(files)
        after, states = predict(files, CAT, targets, CORE, "update-all")
        self.assertEqual(files, original)
        self.assertEqual(states[a], "updated")
        for key in (b,c,d,e,"custom"):
            self.assertEqual(states[key], "skip")
        for key in CAT:
            if states[key] == "updated":
                original[f".helpers/{key}.md"] = targets[key].content
                original["AGENTS.md"] = original["AGENTS.md"].replace(
                    CAT[key].route(key, CORE), targets[key].route(key, CORE))
        self.assertEqual(after, original)

    def test_preserve_other_routes_and_reject_unsafe(self):
        name = "idea-capture"
        files = installed(CAT)
        before = dict(files)
        out, _ = predict(files, CAT, {}, CORE, "remove", [name])
        self.assertEqual(out, installed({k:v for k,v in CAT.items() if k != name}))
        self.assertEqual(files, before)
        for key in (".helpers", ".helpers/idea-capture.md", "AGENTS.md"):
            blocked = dict(files, **{key:None})
            for action in ("install","update-all","remove","reinstall"):
                self.assertEqual(predict(blocked, CAT, CAT, CORE, action, [name])[0], blocked)
        for baseline in ({}, {name:newer(CAT[name])}):
            self.assertEqual(predict(files, baseline, CAT, CORE, "remove", [name])[0], files)
        with self.assertRaises(ValueError):
            predict(files, CAT, CAT, CORE, "install", ["../other"])

    def test_workspace_comparison(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from evaluate import digest, snapshot, verify
        name = "idea-capture"
        expected = installed({name: CAT[name]})
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for path, data in EMPTY.items():
                target = root / path
                target.parent.mkdir(exist_ok=True)
                target.write_bytes(data)
            evidence = dict(fixture={p:digest(v) for p,v in EMPTY.items()},
                            before=snapshot(root), protected=["idea-capture"],
                            deliverable="Installed idea-capture",
                            expected={p:digest(v) for p,v in expected.items()})
            (root / ".helpers").mkdir()
            (root / ".helpers/idea-capture.md").write_bytes(CAT[name].content)
            self.assertEqual(verify(dict(evidence, after=snapshot(root))), ["after mismatch: AGENTS.md"])
            (root / "AGENTS.md").write_bytes(expected["AGENTS.md"])
            self.assertEqual(verify(dict(evidence, after=snapshot(root))), [])
            (root / "docs/IDEAS.md").unlink()
            self.assertEqual(verify(dict(evidence, after=snapshot(root))), ["after mismatch: docs/IDEAS.md"])
