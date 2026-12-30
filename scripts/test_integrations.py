"""Offline checks for the optional prompt catalogue. No tool installation."""
import unittest
from validate_helpers import ROOT, catalogue_row, parse, test_catalogue as exercise_invalid_rows, validate_catalogue

CORE = (ROOT / "VERSION").read_text().strip()
HELPERS = ROOT / "helpers"
TOOLS = HELPERS / "integrations"


class Integrations(unittest.TestCase):
    def test_index_and_contracts(self):
        self.assertFalse(TOOLS.is_symlink())
        self.assertFalse((TOOLS / "README.md").is_symlink())
        seen = {p.stem for p in HELPERS.glob("*.md")}
        rows = []
        for p in sorted(TOOLS.iterdir()):
            if p.name == "README.md":
                continue
            self.assertTrue(p.is_file() and not p.is_symlink() and p.suffix == ".md", p)
            body = p.read_text()
            data = parse(body, p.stem, CORE)
            self.assertNotIn(data["id"], seen)
            seen.add(data["id"])
            self.assertEqual((data["category"], data["activation"]), ("integration", "on-demand"))
            for phrase in ("[Official source](https://", "## User setup", "helpers/integration-manager.md",
                           "## Authority and verification", "ADP Core"):
                self.assertIn(phrase, body, p)
            rows.append(catalogue_row(data, p.name))
        self.assertGreaterEqual(len(rows), 5)
        index = (TOOLS / "README.md").read_text()
        validate_catalogue(index, rows)
        self.assertEqual(exercise_invalid_rows(index, rows), 10)

    def test_routes_and_boundaries(self):
        manager = (HELPERS / "integration-manager.md").read_text()
        for term in ("read-only", "user", "original channel", "one writer", "consuming environment",
                     "Removing a Helper preserves the application", "authorization"):
            self.assertIn(term, manager)
        self.assertIn("](integrations/README.md)", (HELPERS / "README.md").read_text())
        self.assertIn("](../helpers/integrations/README.md)", (ROOT / "docs/COMMANDS.md").read_text())
        for file in ("ADP.md", "ADP.min.md"):
            body = (ROOT / file).read_text()
            self.assertIn("[Helper Actions and integrations]", body)
            self.assertNotIn("helpers/integrations/", body)
            for path in TOOLS.glob("*.md"):
                if path.stem != "README":
                    self.assertNotIn(path.stem + ".md", body)

    def test_large_index_needs_no_body_reads(self):
        # Exercise only table validation, not an agent context measurement.
        header = (TOOLS / "README.md").read_text().split("| [", 1)[0]
        rows = [f"| [Example {i}](tool-{i}.md) | tool-{i} | integration | 1.0.0 | on-demand | Example. |"
                for i in range(500)]
        validate_catalogue(header + "\n".join(rows), rows)
