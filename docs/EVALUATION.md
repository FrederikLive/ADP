# Maintainer evaluation tools

Run from the ADP source checkout with Python 3.12. All tools are offline. Never run these in a target's adopted copy. Keep keys, prompts, outputs, traces and private project material outside Git. No agent, provider, scheduler or production project is needed for the controls.

## Before running a model

Run `python -B scripts/validate.py`. The workflow runs this same command. The sample lifecycle in `scripts/helper_lifecycle.py` predicts a canonical synthetic fixture, not every valid project layout. It uses the official metadata parser. Start with a trusted selected source and preapproved pins. It does not authenticate sources, install software, act on the target or decide whether a real person consented. See `scripts/test_helper_lifecycle.py` for executable examples using the current catalogue.

Freeze one small disposable, quiescent input tree per case. Keep prompts, adopted distributions, metadata and evidence outside the measured tree when comparing different revisions. Record their hashes separately. Do not scan a live project. Use no links, secrets or special files. Use the same input paths and content for matched runs. Capture the fixture once and define the expected tree independently before either run. Read-only actions expect the original hashes. The fixture oracle can supply expected bytes for mutation cases.

```sh
python -B scripts/evaluate.py snapshot /tmp/synthetic-case > /tmp/fixture.json
python -B scripts/evaluate.py compare /tmp/matched-runs.json
python -B scripts/evaluate.py summarize /tmp/timings.json
python -B scripts/audit_context.py --full > /tmp/context.json
```

All examples assume unused output paths in a private evaluation area. Snapshot returns relative file names and SHA-256 values. Compare contents, additions and removals. Directory metadata, transient writes, permission changes and equal-byte rewrites need separate observation. A real no-op requires a write trace. For cold recovery use a fresh session without chat memory and check the reported objective, approved next action and gates independently.

## Adapter contract

A matched-runs file is a JSON array with one prior and one candidate record per case, arm, model, load class and exact prompt SHA-256. Supply the entire snapshot objects inline. The example shows one record. Replace example hashes with measured values and supply its counterpart with a different revision and side. Use a distinct case ID for repeated attempts.

```json
{
  "case": "C02",
  "arm": "compact",
  "model": "fixture",
  "load": "shared",
  "prompt_sha256": "<64 lowercase hex characters>",
  "revision": "<40 lowercase hex characters>",
  "side": "prior",
  "fixture": {"STATUS.md": "<sha256>"},
  "before": {"STATUS.md": "<sha256>"},
  "expected": {"STATUS.md": "<sha256>"},
  "after": {"STATUS.md": "<sha256>"},
  "deliverable": "Gate OPEN",
  "protected": ["Gate OPEN"],
  "expected_helpers": [],
  "trace": {"ordered_tool_events": [{"step_index": 1, "tool": "read_file", "path": "AGENTS.md"}]}
}
```

Capture the actual requested artifact, including multipart messages. For prose edits check the edited text. A response acknowledgment is insufficient. The English acknowledgment filter is a triage heuristic. Verify substantive content by review. Protected strings are case-sensitive substrings, not a meaning check. Keep each run's expected state independent of its observed state. For ordinary use include expected_helpers and a complete direct-read trace. Omit both for scoped lifecycle inspection or unsupported tracing and record the coverage gap in the report. See the [trace limits](../RESEARCH/2026-12-20-HELPER-RECOVERY.md). Compare exits 1 on candidate discrepancies and prints both sides. A clean result covers only the supplied checks.

Summarize accepts a separate JSON array per comparable cohort with optional numeric seconds and integer input_tokens and output_tokens. Use null for missing measurements. It reports coverage and medians. Keep different providers, concurrency, load and prompt sizes separate. Never convert byte counts to token usage.

## Blinded secondary review

Have an operator manually sanitize copies and remove telemetry, arm hints, path disclosures and previous scores. Preserve protected content. Use a private, access-controlled directory for the key, separate from the reviewer packet. The randomizer checks some obvious markers only. Inspect the result before sharing. Send the task, deliverables and public rubric to a fresh reviewer.

```sh
python -B scripts/blind_packet.py answers.json --private-key private/key.json > review.json
python -B scripts/evaluate.py score scores.json --key private/key.json --lock "$RECORDED_SHA256"
```

Input answers map neutral IDs to task, core and helper strings. The reviewer returns a JSON object such as:

```json
{"cases":{"Q01":{"Output_A":[2,2,2,2,2],"Output_B":[2,1,2,2,2],"critical_observed":[]}}}
```

Score accuracy, preservation of meaning and scope, specificity, clarity and task/authorization compliance in order. Use 0 for absent or incorrect, 1 for partial and 2 for fully satisfied. Record critical output labels separately. Freeze the complete score file and independently record its SHA-256 before revealing assignments. A digest checks integrity only. The key maps each case to core and helper labels. Keep held-out cases in a separate packet. Never use totals to override critical failures, incomplete evidence or the maintainer's release decision.
