#!/usr/bin/env python3
import json, re, subprocess, sys
from pathlib import Path
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parents[1]
REQ=["ADP.md","ADP.min.md","AGENTS.md","README.md","LICENSE","VERSION","CHANGELOG.md","CITATION.cff","CONTRIBUTING.md","GOVERNANCE.md","SECURITY.md","CLAUDE.md","GEMINI.md",".github/copilot-instructions.md","examples/BOOTSTRAP_PROMPT.md","docs/USING_ADP.md","docs/UPDATING_ADP.md","docs/COMMANDS.md","docs/MINIFIED.md","docs/CONFORMANCE.md","docs/COMPATIBILITY.md","docs/VERSIONING.md","docs/GLOSSARY.md","wiki/Home.md","wiki/Getting-Started.md","wiki/Conformance-and-Versioning.md","wiki/FAQ.md","wiki/_Sidebar.md","wiki/_Footer.md","schema/work.schema.json","schema/agent-policy.schema.json","examples/AGENT_POLICY.json","docs/AGENT_ORCHESTRATION.md","wiki/Capability-aware-Assignment.md","scripts/validate_agent_policy.py"]
REQ += ["RESEARCH/README.md","wiki/Optional-Helpers.md","helpers/README.md","docs/HELPERS.md","docs/HELPER-IMPLEMENTATION.md","scripts/validate_helpers.py","scripts/validate_greenfield.py"]
errors=[]
for x in REQ:
    if not (ROOT/x).exists(): errors.append("Missing required file: "+x)
v=(ROOT/"VERSION").read_text().strip()
adp=(ROOT/"ADP.md").read_text()
if f"Version {v}" not in adp: errors.append("ADP.md version mismatch")
if "ADP means Agent Development Protocol" not in adp: errors.append("ADP identity missing")
if "Reading and conformance policy" not in adp: errors.append("ADP.md reading policy missing")
if "EXTERNAL ANALYSIS INTAKE & RECONCILIATION PROTOCOL" not in adp: errors.append("ADP.md external-analysis protocol missing")
mini=(ROOT/"ADP.min.md").read_text()
if f"version:** {v}" not in mini: errors.append("ADP.min.md version mismatch")
if f"**End compact ADP {v}.**" not in mini: errors.append("ADP.min.md footer version mismatch")
if "Reading and conformance policy" not in mini: errors.append("ADP.min.md reading policy missing")
if "External analysis intake and reconciliation" not in mini: errors.append("ADP.min.md external-analysis protocol missing")
if "Intake file identification, naming, and storage" not in adp: errors.append("ADP.md external-analysis naming policy missing")
if "Original filename and source path (exact)" not in adp: errors.append("ADP.md reconciliation source metadata missing")
if "Intake file identification, naming, and storage" not in adp: errors.append("ADP.md external-analysis naming policy missing")
if "short-id" not in mini or "short-id" not in adp: errors.append("External-analysis naming convention missing")
if "Original filename and source path (exact)" not in adp: errors.append("External-analysis reconciliation source metadata missing")

# Optional, on-demand guides must remain discoverable without normal-session reads.
update_guide=(ROOT/"docs/UPDATING_ADP.md").read_text()
request_catalogue=(ROOT/"docs/COMMANDS.md").read_text()
agent_template=(ROOT/"templates/AGENTS.md.template").read_text()
for name, body in (("ADP.md",adp),("ADP.min.md",mini),("AGENTS.md template",agent_template)):
    if "UPDATING_ADP.md" not in body: errors.append(name+" missing update-guide discovery")
    if "COMMANDS.md" not in body: errors.append(name+" missing optional command catalogue discovery")
if "Observatory" not in request_catalogue: errors.append("ADP Actions catalogue missing Observatory example")
if not request_catalogue.startswith("# ADP Actions"):
    errors.append("Human-facing command catalogue must use the ADP Actions title")
for phrase in ("Show project blockers","Why did we make this decision?","Check documentation consistency","What changed since the last milestone?"):
    if phrase not in request_catalogue:
        errors.append("ADP Actions catalogue missing optional request example: "+phrase)
if "no background" not in request_catalogue.lower() and "no automatic" not in request_catalogue.lower():
    errors.append("ADP Actions catalogue missing no-background-work boundary")
for phrase in ("Check ADP for updates","Update ADP","Migrate to ADP"):
    if phrase not in update_guide: errors.append("Update guide missing distinct intent: "+phrase)
if "Do not routinely search" not in update_guide and "during routine development" not in update_guide:
    errors.append("Update guide missing no-background-check boundary")
if "read-only" not in update_guide.lower(): errors.append("Update guide missing read-only check boundary")

# Keep public/versioned derivatives aligned with the canonical protocol version.
cff=(ROOT/"CITATION.cff").read_text()
readme=(ROOT/"README.md").read_text()
changelog=(ROOT/"CHANGELOG.md").read_text()
minified_doc=(ROOT/"docs/MINIFIED.md").read_text()
versioning=(ROOT/"docs/VERSIONING.md").read_text()
wiki_home=(ROOT/"wiki/Home.md").read_text()
wiki_versioning=(ROOT/"wiki/Conformance-and-Versioning.md").read_text()
wiki_faq=(ROOT/"wiki/FAQ.md").read_text()
wiki_sidebar=(ROOT/"wiki/_Sidebar.md").read_text()
wiki_footer=(ROOT/"wiki/_Footer.md").read_text()
if f'version: "{v}"' not in cff: errors.append("CITATION.cff version mismatch")
if f"ADP-{v}-blue.svg" not in readme: errors.append("README protocol-version badge mismatch")
if f"## [{v}]" not in changelog: errors.append("CHANGELOG missing current version entry")
if f"ADP {v}" not in minified_doc: errors.append("docs/MINIFIED.md version mismatch")
if f"v{v}" not in versioning: errors.append("docs/VERSIONING.md recommended tag mismatch")
if f"ADP {v}" not in wiki_home: errors.append("wiki/Home.md current version mismatch")
if f"**{v} —" not in wiki_versioning: errors.append("wiki/Conformance-and-Versioning.md current version mismatch")
if "external analysis intake & reconciliation" not in wiki_home.lower(): errors.append("wiki/Home.md external-analysis overview missing")
if "external audit or ai-generated analysis report" not in wiki_faq.lower(): errors.append("wiki/FAQ.md external-analysis guidance missing")
if f"**Current version:** {v}" not in wiki_sidebar: errors.append("wiki/_Sidebar.md current version mismatch")
for label, body in (("wiki/Home.md",wiki_home),("wiki/_Sidebar.md",wiki_sidebar)):
    if "(Optional-Helpers.md)" not in body: errors.append(label+" missing Helper navigation")
if "Do I need ADP Helpers?" not in wiki_faq: errors.append("wiki/FAQ.md missing Helper question")
if "(RESEARCH/README.md)" not in readme: errors.append("README missing research archive")
if f"Version {v}" not in wiki_footer: errors.append("wiki/_Footer.md current version mismatch")
anchors=["Capability-aware agent assignment","harness_native","subscription_quota_aware","Lead Programmer","Director","failover","short-id","original filename","Authorization Envelope","Autonomous continuation","Transition transparency","Transition Brief","Delegated and concurrent execution","Execution Brief","READ_ONLY","MUTATING","Concurrent mutation isolation","reconciliation","unlanded","Next recommended phase","Exact next action","Soft checkpoint","Hard checkpoint","VERIFIED","FAILED","NOT RUN","NOT AVAILABLE","Continuity protocol","Cold-start successor","WORK.json","Git and file safety","Security and external side effects","Definition of done","Reading and conformance policy","External analysis intake and reconciliation","PARTIALLY CONFIRMED","ALREADY RESOLVED","UNRESOLVED"]
for a in anchors:
    if a.lower() not in mini.lower(): errors.append("ADP.min.md missing semantic anchor: "+a)
ratio=len(mini.encode())/max(1,len(adp.encode()))
if ratio>0.40: errors.append(f"ADP.min.md too large: {ratio:.1%} of canonical (max 40%)")
if ratio<0.05: errors.append(f"ADP.min.md suspiciously small: {ratio:.1%} of canonical")
for p in ROOT.rglob("*.json"):
    try: json.loads(p.read_text())
    except Exception as e: errors.append(f"Invalid JSON {p}: {e}")
link=re.compile(r"\[[^\]]+\]\(([^)]+)\)")
for p in ROOT.rglob("*.md"):
    for t in link.findall(p.read_text()):
        t=t.strip().strip("<>")
        if not t or t.startswith(("http://","https://","mailto:","#")): continue
        t=unquote(t.split("#",1)[0].split("?",1)[0])
        if t and not (p.parent/t).resolve().exists(): errors.append(f"Broken local link: {p.relative_to(ROOT)} -> {t}")
if not (ROOT/"scripts/validate_agent_policy.py").exists(): errors.append("Missing agent-policy test script")
else:
    a=subprocess.run([sys.executable,str(ROOT/"scripts/validate_agent_policy.py")],capture_output=True,text=True)
    if a.returncode: errors.append("Agent-policy tests failed: "+(a.stderr or a.stdout))
if not (ROOT/"scripts/validate_git_policy.py").exists(): errors.append("Missing Git policy test script")
else:
    p=subprocess.run([sys.executable,str(ROOT/"scripts/validate_git_policy.py")],capture_output=True,text=True)
    if p.returncode: errors.append("Git policy test failure: "+(p.stderr or p.stdout))
if (ROOT/"scripts/validate_helpers.py").exists():
    h=subprocess.run([sys.executable,str(ROOT/"scripts/validate_helpers.py")],capture_output=True,text=True)
    if h.returncode: errors.append("Helper tests failed: "+(h.stderr or h.stdout))
    else: print(h.stdout.strip())
trace = subprocess.run([sys.executable, str(ROOT / "scripts/check_helper_trace.py")], capture_output=True, text=True)
if trace.returncode: errors.append("Helper trace controls failed: " + (trace.stderr or trace.stdout))
else: print(trace.stdout.strip())
if (ROOT/"scripts/validate_greenfield.py").exists():
    g=subprocess.run([sys.executable,str(ROOT/"scripts/validate_greenfield.py")],capture_output=True,text=True)
    if g.returncode: errors.append("Greenfield regression checks failed: "+(g.stderr or g.stdout))
    else: print(g.stdout.strip())
for script in ("test_evaluation", "test_helper_lifecycle", "evaluate", "helper_lifecycle",
               "audit_context", "blind_packet"):
    if not (ROOT / "scripts" / (script + ".py")).is_file():
        errors.append("Missing evaluation module: " + script)
suite = subprocess.run(
    [sys.executable, "-B", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"],
    cwd=ROOT, capture_output=True, text=True,
)
if suite.returncode:
    errors.append("Maintainer tests failed: " + suite.stderr + suite.stdout)
else:
    print(suite.stderr.strip())
print("ADP repository validation")
print(f"Compact distribution: {len(mini.encode()):,} bytes / {len(adp.encode()):,} bytes = {ratio:.1%}")
for e in errors: print("ERROR:",e)
if errors: sys.exit(1)
print(f"VERIFIED: {len(REQ)} required files")
