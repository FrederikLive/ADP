"""Offline protocol guards and synthetic lifecycle tests, not live model results."""
import unittest

from check_helper_trace import check
from helper_lifecycle import Copy, predict
from validate_helpers import ROOT


class Discovery(unittest.TestCase):
    def test_core_and_compact_boundaries(self):
        full, compact = ((ROOT / name).read_text() for name in ("ADP.md", "ADP.min.md"))
        discovery = next(line for line in full.splitlines() if line.startswith("Exploration alone authorizes"))
        self.assertIn("neither application bootstrap nor production work", discovery)
        self.assertIn("docs/DISCOVERY.md", discovery)
        self.assertIn(discovery, compact)
        self.assertLess(compact.index(discovery), compact.index("Greenfield:"))
        for body in (full, compact):
            for anchor in ("proactively consider complementary features", "No quota",
                           "Required fixes stay in scope", "Deduplicate against prior decisions",
                           "only on new evidence", "Record worthwhile candidates once",
                           "agent origin, date, triggering work, benefit, effort and tradeoff",
                           "Read-only or non-owning workers report", "Surface high-value suggestions",
                           "No Helper required", "SUGGESTIONS.md"):
                self.assertIn(anchor, body)
            self.assertNotIn("helpers/project-discovery.md", body)

    def test_guide_and_actions(self):
        guide = (ROOT / "docs/DISCOVERY.md").read_text()
        for term in ("No files", "RESEARCH/PRODUCT.md", "docs/PRODUCT.md", "SUGGESTIONS.md",
                     "newest version has no automatic precedence", "public exposure",
                     "existing continuity record", "approved behaviour", "agent suggestion"):
            self.assertIn(term, guide)
        actions = (ROOT / "docs/COMMANDS.md").read_text()
        for phrase in ("Resume discovery", "Prepare the project", "Show agent suggestions"):
            self.assertIn(phrase, actions)

    def test_research_survives_helper_lifecycle(self):
        name = "project-discovery"
        core = (ROOT / "VERSION").read_text().strip()
        source = Copy((ROOT / "helpers/project-discovery.md").read_bytes(), "a"*40)
        metadata = source.metadata(name, core)
        self.assertEqual((metadata["category"], metadata["activation"]), ("workflow", "on-demand"))
        original = {"AGENTS.md": b"# Instructions\n", "RESEARCH/PRODUCT.md": b"concept",
                    "RESEARCH/DESIGN/v001/index.html": b"preferred",
                    "RESEARCH/DESIGN/v002/index.html": b"rejected",
                    "docs/PRODUCT.md": b"approved", "SUGGESTIONS.md": b"deferred"}
        copies = {name: source}
        files, _ = predict(original, {}, copies, core, "install", [name])
        self.assertEqual(set(files) - set(original), {".helpers/project-discovery.md"})
        self.assertEqual(files["AGENTS.md"], original["AGENTS.md"] + source.route(name, core))
        restored, _ = predict(files, copies, {}, core, "remove", [name])
        self.assertEqual(restored, original)

    def test_selective_loading(self):
        def trace(*paths):
            return {"ordered_tool_events": [
                dict(tool="read_file", step_index=i, path=path)
                for i, path in enumerate(("AGENTS.md", *paths))]}
        selected = ".helpers/project-discovery.md"
        self.assertFalse(check(trace(), set()))
        self.assertTrue(check(trace(selected), set()))
        self.assertFalse(check(trace(selected), {"project-discovery"}))
        for extra in ("idea-capture", "design-research", "integration-manager"):
            self.assertTrue(check(trace(selected, f".helpers/{extra}.md"), {"project-discovery"}))
