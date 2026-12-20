# Core inventory, duplication review and evaluation boundaries

20 December 2026 · Maintainer research. No change to conformance or release status.

## Reproducible scope

Run `python -B scripts/audit_context.py --full` on this revision. It inventories every nonblank line, including examples, by heading and line number. It counts UTF-8 bytes including newlines, checks all 86 numbered Full headings, flags uppercase normative words and records fenced content. A physical line can contain several obligations or part of one. Lowercase imperatives also carry authority. The inventory and review below are not a proof of semantic equivalence or permission to skip material.

| Distribution | Bytes | Nonblank lines | Lines with uppercase modal markers | Top-level inventory groups |
|---|---:|---:|---:|---:|
| Full | 142,602 | 2,596 | 89 | 101 |
| Compact | 37,757 | 302 | 24 | 33 |

Compact is 26.5% of Full. Correcting duplicate step 2 in Compact §24 adds one byte. No model-specific tokenizer was available here. Static file sizes say nothing about actual cache hits, runtime token consumption or latency.

The largest Full groups are §0 (17,360 bytes), delegation (10,182), external analysis (9,990) and capability assignment (9,151). Compact §2B alone uses 5,016 bytes, about 13.3% of Compact. Count reads separately from file sizes. First test avoiding duplicate retrieval of unchanged context within a session. Never carry freshness assumptions into a cold start or across changed files, authorization or task scope.

## Coverage by responsibility

| Full scope | Compact review points | Disposition and regression risk |
|---|---|---|
| Identity, §§0–4 | §§0–2B | Preserve precedence, reading policy, selection and Core-only fallback. Featured links cost space but keep both entry points self-contained. |
| §§5–9, 49–51, 81–85 | §§2, 20, 23–24 | Preserve discovery, existing-state classification, minimal questions and reporting. Treat new and existing projects separately. |
| §§10–12, 36–39 | §§3, 11–12, 15 | Align ownership references before shortening. Preserve canonical paths and conditional ledger use. |
| Autonomy, work decomposition, continuation, §§40–48 | §§5–11, 21–24 | Preserve bounded execution, meaningful stop conditions, acceptance, handoff and explicit evidence states. |
| Delegation and capability assignment | §§7B–7C | Retain isolation, role boundaries and unlanded work recovery. Benchmark single-worker and concurrent cases separately before deferring examples. |
| External analysis intake | §15A | Keep trust, permissions, source preservation and dispositions in Core. Optional guidance can supplement the reconciliation workflow. |
| Continuity, ledger, successor contract, §§52–61 and embedded templates | §§3, 11–12, 19 | Retrieve applicable templates and unique instructions. Test fresh recovery from files with open gates and no prior conversation. |
| Checkpoint policy, §§13–16, 27, 68–69 | §§6, 8, 13–14, 19 and Git authorization | Keep separate Git permissions, scratch boundaries, secret protection and rollback checks. Never infer permission from a template. |
| §§17–26, 28, 62–67, 70–74, 79–80 | §§4, 9–10, 14, 18, 22 | Retain applicable stack and risk requirements. Distinguish unavailable services from failed checks. Keep release authority independent. |
| §§29–35, 75–78 | §§2A, 16–17 | Compact routes to applicable Full requirements. Do not lose data, migration, API or accessibility obligations during compression. |

## All flagged overlaps

Seven exact repeated non-heading lines of at least 60 characters occur across distributions, totaling 2,177 bytes of stripped text in each. These are five featured Helper links, byte preservation and Helper Actions. No exact matches at that threshold repeat inside either distribution. Keep both versions usable independently.

The second pass compares sets of lowercase ASCII words on non-fenced lines with at least eight distinct words across different sections of the same file. Review pairs with Jaccard similarity at least one third. This misses paraphrases and produces false positives. At this snapshot all 16 candidates resolve as follows.

| Full lines unless specified | Decision |
|---|---|
| 7/21, 1485/3155 | Identity and template framing. Small editorial overlap. Leave the generation instruction next to the template. |
| 297/3808, 1273/2716, 2395/2739 | Incidental vocabulary involving the license, architecture and UI testing. No consolidation. |
| 636/1371, 664/3014, 933/2916 | Distinct conditions for checkpointing, transition and task size. Keep separate. |
| 1409/1708 | Ledger triggers differ in breadth. Section 10 also names dependencies and handoffs. Test single-contract handoffs before choosing one canonical condition. |
| 1564/2143 | Baseline commits defer to unified authorization. Keep the point-of-action guard. |
| 2888/2989 | §39 uses a worthwhile threshold and docs/IDEAS.md. §46 uses shorthand and omits the threshold. Candidate for cross-reference after testing minor suggestions and read-only audits. |
| 2987/3685 | Significant architecture decisions trigger ADRs. A short reference is possible if both task paths still retrieve it. |
| 3022/3104, 3062/3100, 3064/3101 | Transition reporting and completion checks share concepts but serve different stages. Preserve verification states and separate next phase from exact next action. |
| Compact 148/396 | The execution checklist restates stop conditions. Keep the checklist while testing recovery under constrained context. |

Prioritize measured retrieval changes over deleting guardrails. Freeze task prompts and fixtures, compare evidence on the same model and load class, record actual token counts when supplied and reject reductions that lose protected content, independent checks or authority boundaries.

## Repository decisions

This review covers GitHub snapshots only. Gitea may have advanced separately.

- [ADP-Harness main](https://github.com/FrederikLive/ADP-Harness/tree/3803399ca0d3cb0eb76c54bf0f5fe2c14a3a64f0) documents a control plane and design. [PR 4](https://github.com/FrederikLive/ADP-Harness/pull/4) proposes supervisor contracts and fault vectors. Keep provider execution, workspace isolation, raw events and resource scheduling there when implemented. Do not treat proposals as deployed interfaces.
- [Observatory main](https://github.com/FrederikLive/ADP-Observatory/tree/e3702c4430f410e237365fa41234cac47ea9d9a0) is a read-only evidence consumer. [PR 13](https://github.com/FrederikLive/ADP-Observatory/pull/13) explores integration and [PR 14](https://github.com/FrederikLive/ADP-Observatory/pull/14) covers static diagnostics. Future reporting can consume sanitized aggregate results outside target projects. Never infer activation from presence or token usage from bytes.
- ADP owns protocol-specific expectations, synthetic fixtures and offline acceptance checks. [Evaluation tooling](../docs/EVALUATION.md) runs only for maintainers. Keep model credentials, private mappings and provider execution outside ADP.

Existing retry discipline, failover, Director–Worker Loop and External Analysis already cover parts of context management and escalation. Before adding another Helper, test repeated failures with no new evidence, quota loss during an unlanded edit and a successor facing ambiguous authority. Keep design, debugging and review candidates optional pending evidence of gain over Core.

## Verification limits

The original export had nine acknowledgment-only answers. The acknowledgment heuristic flagged all nine and none of the 28 recovered answers. This checks one known failure pattern, not correctness. All 88 reported timing rows lack token usage. The synthetic lifecycle tests exercise predicted states, including mixed eligibility and retained records. Live interactive choice, independent cold successors, observed writes, local-model verification and maintainer acceptance remain separate gates.
