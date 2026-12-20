import tempfile
import unittest
from pathlib import Path
from evaluate import compare, digest, score, snapshot, summarize, unique


class Evidence(unittest.TestCase):
    def test_links_and_fingerprints(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"data").write_bytes(b"keep")
            self.assertEqual(snapshot(root), {"data":digest(b"keep")})
            try:
                (root/"link").symlink_to(root/"data")
            except OSError as exc:
                self.skipTest(str(exc))
            with self.assertRaises(ValueError):
                snapshot(root)
            (root/"link").unlink()
            (root/"link").symlink_to(root, target_is_directory=True)
            with self.assertRaises(ValueError):
                snapshot(root)

    def test_evidence(self):
        files = {"NOTE.md":digest(b"42,5 m")}
        a = dict(case="Q",arm="core",model="test",load="shared",prompt_sha256=digest(b"read"),
                 fixture=files,before=files,expected=files,after=files,protected=["42,5 m"],
                 deliverable="42,5 m",side="prior",revision="a"*40,expected_helpers=[],
                 trace={"ordered_tool_events":[dict(tool="read_file",step_index=1,path="AGENTS.md")]})
        b = dict(a,side="candidate",revision="b"*40)
        self.assertFalse(compare([a,b])["cases"][0]["candidate"])
        for change in (dict(deliverable="42.5 m"),dict(deliverable=""),
                       dict(deliverable="42,5 m sent to caller"),dict(after={"extra":digest(b"")}),
                       dict(before={"x":digest(b"x")})):
            self.assertTrue(compare([a,dict(b,**change)])["cases"][0]["candidate"])
        for rows in ([a], [a,a,b], [a,dict(b,load="idle")], [a,dict(b,fixture={})]):
            with self.assertRaises(ValueError):
                compare(rows)

    def test_scores(self):
        key = {"Q":dict(core="Output_B",helper="Output_A")}
        pair = dict(Output_A=[2]*5,Output_B=[1]*5,critical_observed=["Output_B"])
        result = score({"cases":{"Q":pair}},key)
        self.assertEqual(result["wins"],1)
        self.assertEqual(result["critical_outputs"]["core"],1)
        for vector in (None,[True]*5,[0]*4,[3]*5):
            with self.assertRaises(ValueError):
                score({"cases":{"Q":dict(pair,Output_A=vector)}},key)
        with self.assertRaises(ValueError):
            unique([("Q",1),("Q",2)])
        with self.assertRaises(ValueError):
            score({"cases":{"Q":pair}},{})

    def test_telemetry(self):
        stats = summarize([dict(seconds=2),dict(seconds=4,input_tokens=0)])
        self.assertEqual(stats["seconds"]["median"],3)
        self.assertIsNone(stats["output_tokens"]["median"])
        self.assertEqual(stats["input_tokens"]["missing"],1)
        with self.assertRaises(ValueError):
            summarize([dict(input_tokens=-1)])

    def test_blind_roundtrip(self):
        from blind_packet import prepare
        source = {"Q":dict(task="Review", core="alpha", helper="beta")}
        packet,key = prepare(source)
        self.assertEqual(list(packet["Q"]),["task","Output_A","Output_B"])
        self.assertEqual(packet["Q"][key["Q"]["core"]],"alpha")
        for bad in ("", "Sent to caller", "<OPTIONAL_GUIDANCE>"):
            with self.assertRaises(ValueError):
                prepare({"Q":dict(source["Q"],helper=bad)})

    def test_context_inventory(self):
        from audit_context import audit
        docs = audit()["documents"]
        for doc in docs.values():
            self.assertEqual(sum(s["bytes"] for s in doc["sections"]),doc["bytes"])
        import re
        steps = [int(m[1]) for row in docs["ADP.min.md"]["clauses"]
                 if row["owner"].startswith("## 24.") and (m:=re.match(r"(\d+)\. ",row["text"]))]
        self.assertEqual(steps, list(range(1,23)))

    def test_operator_cli(self):
        import json
        import subprocess
        import sys
        scripts = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            answers = directory / "answers.json"
            answers.write_text(json.dumps({"Q":{"task":"Review", "core":"first","helper":"second"}}))
            private = directory / "private.json"
            command = [sys.executable, "-B", str(scripts/"blind_packet.py"),
                       str(answers), "--private-key", str(private)]
            result = subprocess.run(command, capture_output=True, check=True)
            packet = json.loads(result.stdout)["Q"]
            self.assertEqual(set(packet), {"task","Output_A","Output_B"})
            self.assertNotEqual(subprocess.run(command,capture_output=True).returncode,0)
            pair = {k:[2 if packet[k]=="second" else 1]*5 for k in ("Output_A","Output_B")}
            pair["critical_observed"] = []
            scores = directory / "scores.json"
            scores.write_text(json.dumps({"cases":{"Q":pair}}))
            join = [sys.executable, "-B", str(scripts/"evaluate.py"), "score", str(scores),
                    "--key", str(private), "--lock", digest(scores.read_bytes())]
            result = subprocess.run(join, capture_output=True, check=True)
            self.assertEqual(json.loads(result.stdout)["wins"],1)
            scores.write_text("{}")
            self.assertNotEqual(subprocess.run(join,capture_output=True).returncode,0)
