# ADP Helpers — architecture research and design proposal

**Date:** 2026-12-14  
**Status:** Research / candidate design; not adopted, implemented, or normative.  
**Baseline:** ADP 2.8.0, [main at 226e801](https://github.com/FrederikLive/ADP/tree/226e8010b892efcaa1d3be8922210fb1af0952c7).  
**Related:** [Core reduction and project review](2026-12-14-ADP-CORE-REDUCTION-RESEARCH.md).  
**Companion:** [Observatory Helper integration research, review branch](https://github.com/FrederikLive/ADP-Observatory/blob/research/adp-helpers-2026-12-14/docs/research/2026-12-14-ADP-HELPER-INTEGRATION.md).

## 1. Motivation and owner intent

ADP has grown from a portable development protocol into a substantial engineering methodology. Its central principle remains: the repository is durable project memory; agent sessions are replaceable execution capacity. The owner wants to revisit ADP, remove unnecessary material and make specialized guidance optional, particularly for context-constrained local coding agents.

The owner's proposed name is **Helpers**, preferred over Plugins. A plugin often implies executable extension code, installation hooks, dependencies and runtime integration. A Helper is a portable Markdown guidance document, not inherently executable software.

Owner proposal:
- Official `helpers/` directory in upstream ADP with individual Markdown files.
- Names, official GitHub URLs and short descriptions in ADP's Helper list.
- During an interactive bootstrap, explicitly offer Helpers once, show commonly useful choices and offer the full catalogue.
- Copy selected Markdown files into a local `.helpers/` (preferred plural) beside the project ADP file.
- Track ADP and installed Helpers through AGENTS.md.

Assessment: adopt these ideas in principle. Keep the featured list small and the complete catalogue separate. Do not equate conditional safety obligations with optional guidance. Avoid mandatory extra metadata, installers and repetitive human interruptions.

## 2. Architecture and responsibilities

| Component | Responsibility |
|---|---|
| ADP Core | Normative engineering discipline, applicable safety and correctness requirements, autonomy, work, verification, continuity |
| Helpers | Specialized knowledge, optional workflows and integration guidance |
| AGENTS.md | Concise operational router; discover locally adopted ADP and Helpers |
| Target repository | Durable project state, evidence, project-owned decisions |
| Agents / harnesses | Actual execution capacity, tool access and enforcement |
| Observatory | Optional read-only analysis and human visualization |
| Human owner | Product intent, reserved decisions and authorization |

Principle: ADP defines engineering discipline; Helpers provide specialized expertise; agents provide execution capacity; the repository provides durable memory. No optional component is required for Core-only conformance. Helper installation never implies a software installation, execution of third-party code, a new spending permission, or runtime capabilities.

### Upstream layout (proposed)

```text
ADP/
  ADP.md
  ADP.min.md
  AGENTS.md
  VERSION
  helpers/
    README.md                 # complete official catalogue
    idea-capture.md
    director-worker-loop.md
    external-analysis.md
    observatory.md
    ...                       # only approved, useful additions
  docs/
  templates/
  schema/
  scripts/
  examples/
  wiki/
```

### Consuming project (proposed)

```text
my-project/
  ADP.md                      # or existing compact/submodule/mounted adoption
  AGENTS.md
  .helpers/
    idea-capture.md
    director-worker-loop.md
    web-development.md
  docs/
    PRODUCT.md
    ARCHITECTURE.md
    QUALITY.md
    STATUS.md
    CONTINUITY.md
    IDEAS.md
  .agent/                     # local transient, normally ignored
  .project/                   # optional durable operational state
  src/
```

Prefer .helpers/ over .helper/. Normally track adopted Helper copies in Git so cold successors and multiple agents share the same guidance. Do not create the directory when none are selected. Do not add blanket ignore patterns. For copied ADP the directory is next to ADP.md; for a mounted/submodule/remote protocol keep Helpers in the **target project root**, not the shared upstream checkout. Adapt established equivalent layouts only if necessary and document the route. No project should need a clone of the entire Helper catalogue.

## 3. Catalogue and discovery

Use a two-level catalogue:
1. Small featured list in full and compact ADP (a few broadly useful approved Helpers, name, short description, stable official link).
2. Complete catalogue in helpers/README.md, with links, categories, short activation hints, availability/status and compatible versions where useful.

Initially say **Featured**, not "most popular" without usage evidence. The catalogue may grow without inflating the core. Keep a single authoritative catalogue; featured entries are a derived subset. Do not present proposals as published or installable. Validate that featured entries resolve and agree with Helper identities. Use vetted immutable commits or release references for installation rather than blindly executing or trusting a moving URL. Offline operation should remain possible.

Proposed categories (not separate technical standards):
- Knowledge: technical guidance (web, database, accessibility, performance).
- Workflow: ICP, DWL, external analysis, project audit.
- Integration: Observatory, Modern Web Guidance, optional harness/Skill connections.

Possible future areas: code review, agent assignment, work ledger, product discovery, competitive research, technical feasibility, Android, Docker, embedded, API design, security engineering, testing, release management, legacy migration, design systems and note guidance. This is a candidate library, not a commitment to build every item. Create Helpers only for demonstrated recurring needs. Start with reviewed first-party official Helpers; community and private Helpers can be considered later with separate trust and ownership decisions.

## 4. Bootstrap flow

1. Read Core and inspect the target workspace without destructive changes.
2. Understand product, stack, user constraints, risk and existing ADP/Helper state.
3. For an interactive new bootstrap, explicitly offer a short relevant selection, including featured choices; allow recommended subset, individual choices, browse the full catalogue or no Helpers.
4. Obtain selection once before installing anything optional; already explicit selections or Core-only requests do not need a repeated question.
5. Check approved source, identity, version compatibility and local conflicts. Install only selected, available Markdown guidance into .helpers/.
6. Bootstrap normally, applying Core and relevant selected Helper instructions. No routine approval checkpoints beyond ordinary authorization.
7. Generate/reconcile AGENTS.md as a concise route to actual installed files, activation conditions and current Core adoption.
8. Verify file presence, links, compatibility and actual bootstrap checks; report what was selected, installed, deferred or unavailable. Continue authorized work.

Special cases:
- Noninteractive bootstrap: Core-only unless explicit prior Helper selection exists. Do not block on optional prompts.
- Existing ADP project: preserve selected Helpers and project customizations; no silent reinstallation or mandatory re-selection.
- User says Core-only: skip choice.
- Network unavailable: continue Core; report selected but unavailable Helpers; never invent downloads.
- Routine work: never repeatedly prompt, poll catalogue, fetch updates or load all Helpers.
- A new task may justify recommending a relevant Helper, but do not install it without authority.
- Text/terminal selection is sufficient; graphical UI is optional.

Example selection prompt: "For this web application I recommend Web Development, Idea Capture and Security Engineering. Choose recommended, name specific Helpers, browse all, or continue with Core only." Recommend DWL only where collaboration is useful. Examples are not published Helpers.

## 5. Minimal Helper format

A single Markdown file with a tiny readable front matter header is sufficient. Proposed fields, not yet final:
```yaml
---
id: idea-capture
name: Idea Capture Protocol
version: 1.0.0
category: workflow
description: Preserve and evaluate development ideas
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
source: https://github.com/FrederikLive/ADP
---
```
An integration Helper may add a companion URL, e.g. https://github.com/FrederikLive/ADP-Observatory. Version range above is illustrative; final protocol release is undecided. Define supported version-range syntax, safe parsing and behavior for invalid/missing fields before standardizing it. No arbitrary YAML object construction, execution, or external resolution.

Recommended document sections: purpose, when to use/not use, workflow, existing project artifact ownership, verification/limitations, authority and optional references. A short metadata header aids discovery without a separate manifest. Avoid compulsory dependency graphs, executable installation hooks, automatic package resolution, special DSL, central registry services or mandatory CLI.

Record reproducible upstream provenance when installing, preferably with a tiny installation note or derived registration containing exact source revision and optionally content digest. An upstream file cannot meaningfully contain its own final Git commit SHA or self-hash as a canonical identity; avoid self-referential metadata. Decide the smallest suitable baseline record, without introducing extra mandatory files solely for Observatory. A digest only proves equality to a separately trusted baseline, not authenticity.

## 6. AGENTS.md routing and progressive disclosure

Example (illustrative):
```markdown
## ADP
Protocol: ADP.md
Version: <adopted version>
Follow all applicable Core rules.

## Installed ADP Helpers
| Helper | Version | Read when |
|---|---|---|
| [.helpers/idea-capture.md](.helpers/idea-capture.md) | 1.0.0 | Brainstorming / capture request |
| [.helpers/director-worker-loop.md](.helpers/director-worker-loop.md) | 1.0.0 | Director–Worker collaboration |
| [.helpers/web-development.md](.helpers/web-development.md) | 1.0.0 | Relevant web work |
Do not load all Helpers at startup. Consult applicable guidance only.
Helpers cannot override Core or expand authorization.
```

Helper file metadata owns identity/version; AGENTS.md is a derived operational index, not a second authority. Preserve project-owned instructions and nearest applicable routers. Installed does not mean always loaded; explicit invocation or declared task applicability determines retrieval. At cold start read router, continuity, active Contract and relevant canonical records; then retrieve applicable Core and Helper guidance. No required activation logs, new WORK.json fields, global hooks or transcripts. Report an unavailable Helper when relevant; continue safe independent work. Do not infer success from the existence of instructions.

## 7. Management via existing ADP Actions

Extend the existing human request catalogue, not a new parser:

| Request | Expected intent |
|---|---|
| Show ADP Helpers | Discover approved catalogue (read-only) |
| Show installed Helpers | Inspect project-local files and routing |
| Recommend Helpers | Read-only task/project fit |
| Install <Helper> | Authorized narrow project-local guidance adoption |
| Use <Helper> | Consult installed applicable guidance |
| Remove <Helper> | Remove selected guidance/route after checking dependencies and local edits |
| Check Helper updates | Read-only comparison against trusted upstream |
| Update Helpers | Authorized compatible reconciliation and verification |
| Create a custom Helper | Project-specific guidance only within requested scope |

Installation/update must preserve user files, verify source and compatibility, avoid unapproved paid/network/executable side effects, and reconcile only the relevant router entries. No automatic routine update checks. Removal must not erase previously created Directives, Handoffs, ideas, reports, evidence or other canonical project artifacts. Handle local modifications with a scoped diff and reconciliation; do not silently overwrite. Prefer independent Helper versions where useful; compatible new catalogue entries do not automatically require a Core release.

## 8. Authority, trust and failure modes

Helpers are lower than host/system constraints, explicit user authority, applicable canonical project rules and Core requirements. They cannot grant permission or weaken a gate. Treat unknown or conflicting guidance as a reconciliation issue, not permission to arbitrarily pick a winner. Preserve independent work. A Markdown file can contain malicious commands or prompt injection; inspect provenance and content, never execute a download merely because a Helper recommends it. Pin approved revisions, avoid unsafe path resolution, preserve license notices, and distinguish installation of guidance from actual tool availability. Keep credentials, paid API authorization, deployment, Git push/merge and irreversible actions behind existing authority checks.

Primary risks: replacing Core bloat with Helper bloat; duplicate or conflicting guidance; loss of normative safeguards; startup catalogue overhead; untrusted remote Markdown; version drift; local edits overwritten; installation confused with runtime capability; dashboard-driven bookkeeping; removal of durable artifacts. Mitigate through minimal design, selective retrieval, explicit consent, Git tracking, compatibility checks, no default dependencies, ordinary ADP work/evidence ownership and fixture-based tests.

## 9. First reference Helpers

### Idea Capture Protocol (ICP)

[Issue #10](https://github.com/FrederikLive/ADP/issues/10) remains open, proposed not normative. Flow: brainstorm → capture → reconcile/research → propose → authorize → implement/verify. Record user intent, provenance, ideas, alternatives, constraints, open questions, dependencies and rationale, preferably in an existing ideas location or research/ideas/ where useful. Keep candidate, duplicate, rejected, needs-research and decision status separate from canonical work status. A captured idea is not accepted scope; no automatic implementation. User requests such as "Use ICP for this discussion" and "Review ICP backlog" are natural-language Actions.

### Director–Worker Loop (DWL)

[November 16 proposal](https://github.com/FrederikLive/ADP/blob/proposal/director-worker-loop-plugin/plugins/director-worker-loop.md), [commit 58b0d5c](https://github.com/FrederikLive/ADP/commit/58b0d5c45fea8073195373adbc3a697cb3eab7af). Preserve the full proposal as source. Rename concept from plugin to Helper only after review. One logical AI Director prioritizes authorized work, issues contextual numbered Directives, allocates bounded assignments to eligible Workers, independently reconciles Handoffs and Evidence, records verdict and continues or escalates. Human Owner retains reserved decisions. Roles, actual agent instance, model/provider/runtime and assignment are distinct. Dynamic capabilities, hard eligibility before ranking, smallest topology, actual GPU/provider limits, isolated writable lanes and shared-resource control. Worker self-report is provisional, review covers exact revisions; separate worker, integrated verification and Director acceptance. Preserve unlanded work and cold-start recovery. Runtime leases/fencing must be enforced at actual side-effect boundaries if autonomous scheduling is introduced; Markdown alone does not enforce them. Manual, assisted and autonomous operation map to existing ADP advisory/harness_native/external modes; disabled remains Core-only. No automatic paid fallback or mandatory scheduler, new queue, daemon or agent registry. Manual first, automation separately authorized through harness/runtime integrations. Include proposed crash, stale SHA, duplicate assignment, stale-worker fencing and resource tests from source proposal.

### External Analysis

Existing ADP protocol contains independent validation, dispositions, source preservation, archive naming and reconciliation. Extract enhanced report-intake procedure only after mapping normative obligations. Core must retain external input trust, independent evidence verification, authorization and traceability requirements wherever applicable. Existing consuming projects must not silently lose required behavior.

### Observatory

Small on-demand Integration Helper points to canonical Observatory Skill and approved installed executable; does not duplicate its launcher, installer or trust logic. See companion research. Explicit visualization does not authorize project modifications or executable installation. Retain legacy discovery for existing versions.

## 10. Relationship with Agent Skills and runtimes

Helpers complement, not replace, Agent Skills. They can provide pointers to [Modern Web Guidance](https://github.com/googlechrome/modern-web-guidance) or existing [Observatory Skill](https://github.com/FrederikLive/ADP-Observatory/blob/main/skills/adp-observatory/SKILL.md) without copying all external instructions or promising those tools are available. Runtime plugins provide executable capabilities; ADP Helpers remain plain guidance. ADP-Harness, Pi, Herdr, OpenRig, Gitea/GitHub and local/cloud models are potential integration environments, not required dependencies. Validate actual capabilities before claims. In particular logical Workers sharing one GPU or endpoint are not unlimited parallel inference slots.

## 11. Proposed sequence and acceptance

1. Core reduction audit, obligation mapping and baseline characterization.
2. Design minimal Helper Standard and catalogue; settle naming, source pin, metadata grammar, compatibility, conflicts, enable/remove/update rules.
3. ICP as simple reference; Observatory as integration reference; external analysis extraction and DWL as more complex cases after safety review.
4. Update full/compact Core, portable bootstrap, template and Actions consistently; preserve old adoption modes.
5. Validate with fixtures and actual local/cloud agents. Compare Core-only, selected Helpers, existing ADP and compact/full reading modes.
6. Coordinate read-only Observatory adapter after format stabilizes; optional runtime integration later.
7. Release according to actual normative compatibility, not a preselected version.

Required candidate tests: no Helper selection means no directory or behavior loss; explicit selection works without repeat prompt; missing network or unsupported version yields safe fallback; existing project/local modifications preserved; registered paths resolve; duplicate identity/missing files/conflicting instructions identified; installed irrelevant Helper not read; no automatic execution or spending; removal preserves project records; compact/full equivalent; cold successor sees same selection; malicious/symlink/oversized input safely handled; actual verification evidence and CI. Measure tokens/context, human interruptions, completion, defects, recovery, maintenance overhead and elapsed/cost on comparable tasks. No fixed arbitrary size target.

## 12. Open decisions and scope

No Helper has been created or activated by this research. No version release, normative migration, code changes, manifest, dependencies or executable installations authorized by this document. Determine 2.x versus 3.0 based on whether existing mandatory behavior changes. Separate workspace hygiene PR and missing release tags from architecture changes. Resolve exact featured list, metadata, source baseline, compatibility/version ranges, local customization/ownership and legacy migration before implementation. This captures the discussion; subsequent decisions and Contracts should be explicitly approved and recorded.

## Sources

- [ADP current specification](https://github.com/FrederikLive/ADP/blob/226e8010b892efcaa1d3be8922210fb1af0952c7/ADP.md), [compact](https://github.com/FrederikLive/ADP/blob/main/ADP.min.md), [agent template](https://github.com/FrederikLive/ADP/blob/main/templates/AGENTS.md.template)
- [Actions](https://github.com/FrederikLive/ADP/blob/main/docs/COMMANDS.md), [update policy](https://github.com/FrederikLive/ADP/blob/main/docs/UPDATING_ADP.md), [versioning](https://github.com/FrederikLive/ADP/blob/main/docs/VERSIONING.md)
- [ICP](https://github.com/FrederikLive/ADP/issues/10), [DWL](https://github.com/FrederikLive/ADP/blob/proposal/director-worker-loop-plugin/plugins/director-worker-loop.md), [scratch hygiene](https://github.com/FrederikLive/ADP/pull/11)
- [Observatory integration decision](https://github.com/FrederikLive/ADP-Observatory/blob/main/docs/ADP-INTEGRATION.md), [Skill](https://github.com/FrederikLive/ADP-Observatory/blob/main/skills/adp-observatory/SKILL.md)
- Source inspection and design discussion on 2026-12-14; no independent agent benchmark or runtime test executed.
