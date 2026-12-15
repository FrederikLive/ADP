# ADP project review and Core reduction research

**Date:** 2026-12-14  
**Status:** Preliminary research and recommendations; not an approved change to normative ADP.  
**Baseline:** [ADP main 226e8010b892efcaa1d3be8922210fb1af0952c7](https://github.com/FrederikLive/ADP/tree/226e8010b892efcaa1d3be8922210fb1af0952c7), protocol 2.8.0.  
**Related:** [Helper architecture](2026-12-14-ADP-HELPER-ARCHITECTURE.md).

## 1. Where development stopped

| Version / proposal | Date (2026) | Development |
|---|---|---|
| 2.2.0 | Sep 21 | Authorization Envelope, HIGH autonomy, work hierarchy, checkpoints, continuity and cold-start |
| 2.3.0 | Sep 21 | Public repository, universal AGENTS.md, templates/schema/CI |
| 2.4.0 | Sep 23 | Transition Transparency; next phase vs exact next action; compact distribution |
| 2.5.0 | Sep 27 | Safe delegation and concurrent execution; optional ledger metadata |
| 2.6.0 | Oct 17 | REQUIRED/CONDITIONAL/REFERENCE reading; external analysis reconciliation |
| 2.7.0 | Oct 17 | External analysis naming, source integrity and archive traceability |
| 2.7.1 | Oct 18 | Git authorization and bootstrap checkpoint policy |
| 2.8.0 | Oct 23 | Capability-aware assignment, resource policy and safe failover |
| ICP | Open issue #10 | Candidate idea capture, not accepted scope |
| Scratch hygiene | Nov 4 | Open PR #11, conditional workspace hygiene, tests passed at recorded head |
| DWL | Nov 16 | Optional Director–Worker Loop design proposal on separate branch |

Latest main revision on Oct 23: [2.8.0 merge](https://github.com/FrederikLive/ADP/pull/9). Latest design work in reviewed branches: [DWL commit 58b0d5c](https://github.com/FrederikLive/ADP/commit/58b0d5c45fea8073195373adbc3a697cb3eab7af). It added one 221-line design Markdown file, not an installed capability. [Repository validation](https://github.com/FrederikLive/ADP/actions/runs/43962515308) passed; this was not runtime verification. The proposal deferred general plugin discovery, selection, layout, manifests, versions, conflicts, ownership, updates/removal and governance. The owner now prefers "Helpers", plain Markdown and project-local explicit selection.

[Issue #10](https://github.com/FrederikLive/ADP/issues/10) captures ICP (brainstorm, capture, reconcile, propose, authorize, implement); [issue #8](https://github.com/FrederikLive/ADP/issues/8) preserves the Observatory compatibility-first decision. Neither is authorization to implement.

### Scratch hygiene PR #11

An actual project accumulated 160+ root scratch files. The [PR](https://github.com/FrederikLive/ADP/pull/11) proposes contract-scoped ignored .agent/scratch/<contract-id>/<purpose>/, safe metadata inventory, protection of secrets/WIP/backups/test databases, ownership-aware disposal, explicit quarantine and promotion of sanitized durable evidence. Root /scratch_*/ matches directories only; /scratch_* matches files and directories. No broad ignores or git clean -fdx as housekeeping. Five files changed (full/compact, template, validator, changelog). [CI 41906463099](https://github.com/FrederikLive/ADP/actions/runs/41906463099) passed on recorded head 7ddc981. Merge/release only after independent current review; avoid combining maintenance with major modularization. Compatible MINOR release was suggested, not assigned.

### Release and repository maintenance

At review, VERSION and canonical files declare 2.8.0, but the latest GitHub release and tag observed were v2.7.0; only v2.6.0 and v2.7.0 tags were returned. Reconcile against [version policy](https://github.com/FrederikLive/ADP/blob/main/docs/VERSIONING.md) and exact release commits before publishing. The Unreleased changelog contains documentation changes already on main; review grouping with released metadata. Prior 2.7.1 [PR #7 restoration](https://github.com/FrederikLive/ADP/pull/7) recovered accidentally omitted tracked blobs after partial-tree writes; preserve complete trees and verify changed files when creating commits. Do not rewrite history or bypass branch protection.

## 2. What the current protocol actually contains

Full ADP.md measured from the retrieved source: approximately 17,859 whitespace-separated words and 4,453 newline-separated lines (including a trailing empty line). ADP.min.md approximately 3,509 words and 389 lines. Counts are not tokenizer-specific measurements. The embedded template/example region around Sections 52–61 plus subsequent continuity/ledger templates (lines 3352–3898) occupies about 547 lines (~12.3% of full source, ~1,367 whitespace-separated words); the existing standalone templates already provide some equivalent content. Section 83 research rationale is about 317 words. These are preliminary sizing figures, not a measured achievable reduction. The compact distribution already significantly reduces context footprint.

Current reading policy explicitly distinguishes REQUIRED, CONDITIONAL and REFERENCE. Conditional normative obligations remain binding whenever applicable. Routine execution retrieves relevant sections rather than always reading full ADP. Moving already conditional/reference sections may improve maintainability but does not imply proportional savings in actual runtime context. Preserve single-file offline usability and compact/full semantics.

Sources: [full](https://github.com/FrederikLive/ADP/blob/226e8010b892efcaa1d3be8922210fb1af0952c7/ADP.md), [compact](https://github.com/FrederikLive/ADP/blob/main/ADP.min.md), [templates](https://github.com/FrederikLive/ADP/tree/main/templates), [research rationale](https://github.com/FrederikLive/ADP/blob/main/docs/RESEARCH.md).

## 3. Classification framework

Every paragraph or normative clause should eventually be classified with precise source section/line, owner, applicability, rationale, proposed destination, compatibility impact, evidence/test and disposition:
- **CORE**: retain indispensable obligations, including conditional safety/correctness rules.
- **COMPRESS/MERGE**: preserve semantics while reducing repetition and examples.
- **HELPER**: optional enhanced guidance, genuinely separable without losing required behavior.
- **REFERENCE**: explanatory rationale/templates that contain no unique normative rule.
- **REMOVE**: only verified redundant, obsolete or superseded content with traceable rationale.

A section can mix classifications. Never remove unique requirements merely because they occur inside an example or rarely applicable domain. Extract/restatement of such requirements precedes optionalization. Before declaring any extraction backward-compatible, compare behavior of a Core-only agent to the prior applicable obligations. If behavior is intentionally weakened/changed, assess MAJOR release and migration. No arbitrary word-count quota.

## 4. Preliminary section-group assessment (not an exhaustive clause audit)

| Current section / topic | Preliminary recommendation |
|---|---|
| Identity/version history, §0 usage and reading policy | Compress historical summaries; keep mission, portable bootstrap and precedence; add small Helper discovery route only if agreed |
| §§1–3 mission, core philosophy, precedence | CORE; merge repeated rationale; keep canonical ownership and enforcement distinction |
| §§4–12 bootstrap, classification, stack, control plane, work hierarchy, ownership | CORE; minimize repetitive file-tree examples and ceremony; preserve existing adoption modes |
| Authorization Envelope, autonomy and checkpoint policies | CORE; no Helper grants authority |
| External Analysis Intake and Reconciliation | Mixed; retain trust, independent evidence, authorization/traceability obligations; detailed intake/naming/reconciliation procedures are candidate external-analysis.md |
| Delegated and concurrent execution | CORE safety invariants: intent, isolation, scope, provisional results, reconciliation and unlanded-work preservation; enhanced collaboration in DWL Helper |
| Capability-aware assignment/failover (2.8.0) | Candidate agent-assignment.md for advanced scoring/profiles; retain hard eligibility, privacy/payment, continuity, no fabricated capability or unauthorized fallback |
| Continuity and cold-start | CORE; concise durable handoff and exact next action |
| Optional machine-readable WORK ledger | Candidate work-ledger.md for optional configuration/schema examples; preserve existing meaning/status/evidence and compatibility; ledger stays optional |
| Automatic continuation / checkpoint commit | CORE; avoid duplicate authority text |
| §§13–15 Git, deletion, local workspace | CORE safety; separate proposed PR #11; never make cleanup safeguards opt-in |
| §§16–25 compatibility, commands, reproducibility, config, tests, regression, quality, CI | CORE applicable rules; compress examples, preserve executable evidence and compatibility |
| §§26–30 delivery, security, dependencies, architecture, observability | CORE applicable safety and essential engineering; detailed release/security/observability procedures optional |
| §§31–34 UI, accessibility, API, database | CORE applicable correctness/authorization (accessibility and destructive migration safety); specialized web/database/API guidance can be optional |
| §§35–38 generated code, docs freshness/duplication, status discipline | CORE; compress duplicate ownership/maintenance guidance |
| §39 idea discipline | CORE distinction between candidates and authorized scope; advanced ICP optional |
| §§40–48 work lifecycle, verification, review, handoff, definition of done | CORE; consolidate repeated steps without losing gates |
| §§49–51 bootstrap sequencing and migration | CORE; combine common paths and retain differences for existing projects |
| §§52–61 + continuity/ledger examples | REFERENCE/COMPRESS after unique obligations mapped; use standalone templates for long examples, retain minimal offline essentials |
| §§62–68 style/comments/errors/flags/performance/compatibility/licensing | Applicable concise CORE baselines; advanced profiling, design and specialized procedures optional |
| §§69–74 secret scan, deterministic CI, failure policy, no fake completeness/scaffolding/context theater | CORE safety and truthful verification; compress repetition |
| §§75–80 refactoring and canonical architecture/product/design/quality/delivery updates | CORE applicable change and ownership rules |
| §§81–82 bootstrap self-review/report | CORE; shorten duplicate reporting steps where proven |
| §83 research rationale | REFERENCE; consolidate into existing docs/RESEARCH.md, preserve unique rules if any |
| §§84–85 bootstrap directive and final principle | CORE; reconcile repeated checklist, retain actionable single-file bootstrap |
| Optional on-demand ADP maintenance / ADP Actions / Observatory pointers | Candidate maintenance/Observatory Helpers and catalogue; preserve legacy discovery; Actions remain natural-language requests |

Additional helper candidates (not existing published files): project-audit, performance, web-development, release-management, security-engineering. Some would be new specialist guidance rather than extraction of material that already exists. Existing Sections 26–34 and 62–80 have real conditional normative requirements; do not make those disappear when a user declines Helpers.

## 5. Core principles that must survive

Authorization, autonomy, bootstrap, Work Contracts, continuity, verification, Git/file/scratch safety, security, safe delegation, Transition Transparency, done criteria, canonical ownership, applicable engineering correctness and explicit hard-checkpoint limits. Helpers teach specialized ways to accomplish work; Core retains applicable duties. Read-only reporting and actual runtime execution remain distinct.

## 6. Next work: comprehensive audit and empirical testing

1. Freeze exact baseline and build clause inventory for full and compact distributions; cross-reference templates, schema, examples, validator, docs and Wiki.
2. Identify duplicated obligations and genuine optional guidance; propose narrow destinations with migration notes and offline fallback.
3. Produce a traceability matrix mapping each normative baseline clause to retained/compressed/replaced counterpart, explicitly recording any intentionally removed duty and version impact.
4. Review full/compact equivalence and required/conditional retrieval; verify no empty ceremonial files, mandatory registry or external network dependency.
5. Establish reference Helpers in increasing complexity: ICP, Observatory integration, External Analysis extraction, then DWL.
6. Implement selection/router only after standard reviewed. Test existing/cold-start/greenfield/no-network/no-Helper scenarios.
7. Compare controlled agent runs: no protocol, normal AGENTS.md, ADP.min.md, full ADP with current selective reading, modular Core with relevant Helpers. Use matched project tasks, models/harnesses, test suites and authorization. Measure actual tokens/prefill, completion/first-pass acceptance, interventions, defects, regressions, recovery, documentation drift, elapsed time/cost and maintenance overhead. Static words/lines are a proxy only.
8. Validate repository CI and actual behavioral fixtures. Current validation checks file presence, version alignment, semantic anchors, compact size ceiling, policy schema and Git scenarios; it does not establish that agents reliably follow every rule. Keep failed/not-run/not-available evidence explicit.
9. Revisit version and release only after normative diff reviewed. Keep maintenance PRs separately reviewable.

Illustrative sizing only: if a full Core were reduced by 35%, 17,859 × 0.65 ≈ 11,608 words; adding one 700-word Helper yields ~12,308 words (~31% below full baseline). This is not a forecast and not comparable to actual current selective/compact loading without measurement. Goal is smallest safe sufficient protocol, not a fixed reduction percentage.

## 7. Ecosystem relevance

ADP is protocol; optional Helpers are Markdown guidance; Observatory read-only human visualization; ADP-Harness and Pi/Herdr/OpenRig may support execution; GitHub/Gitea provide repository history. Local/cloud agent capacity and GPU limits are runtime facts, not protocol guarantees. Potential DWL use in the owner's multi-agent environment motivates experiments but does not prove integration exists. See [Helper architecture](2026-12-14-ADP-HELPER-ARCHITECTURE.md) and companion [Observatory research](https://github.com/FrederikLive/ADP-Observatory/blob/research/adp-helpers-2026-12-14/docs/research/2026-12-14-ADP-HELPER-INTEGRATION.md).

## 8. Source and status limitations

- [Changelog](https://github.com/FrederikLive/ADP/blob/main/CHANGELOG.md), [release list](https://github.com/FrederikLive/ADP/releases), [versioning](https://github.com/FrederikLive/ADP/blob/main/docs/VERSIONING.md)
- [Conformance](https://github.com/FrederikLive/ADP/blob/main/docs/CONFORMANCE.md), [validator](https://github.com/FrederikLive/ADP/blob/main/scripts/validate.py), [reading policy](https://github.com/FrederikLive/ADP/blob/main/ADP.md)
- [PR #11](https://github.com/FrederikLive/ADP/pull/11), [DWL proposal](https://github.com/FrederikLive/ADP/blob/proposal/director-worker-loop-plugin/plugins/director-worker-loop.md), [ICP #10](https://github.com/FrederikLive/ADP/issues/10).
- GitHub repository inspection, not migrated Gitea/local checkout. Existing CI results inspected; test suite not independently executed. Preliminary section-group classification, not a finished line-by-line normative audit. No protocol change, release, merge, or runtime implementation authorized by this document.
