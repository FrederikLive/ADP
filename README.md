# ADP — Agent Development Protocol

[![Validate](https://github.com/FrederikLive/ADP/actions/workflows/validate.yml/badge.svg)](https://github.com/FrederikLive/ADP/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Protocol Version](https://img.shields.io/badge/ADP-2.9.0-blue.svg)](VERSION)

**ADP (Agent Development Protocol)** is a vendor-neutral protocol for structuring software projects so capable AI coding agents can bootstrap, understand, build, test, verify, continue, recover, and hand work to another agent with minimal unnecessary human intervention.

The central design principle is:

> **The repository is durable project memory. Agent sessions are replaceable execution capacity.**

## Canonical specification

The normative protocol is:

**[`ADP.md`](ADP.md)** — full canonical specification

**[`ADP.min.md`](ADP.min.md)** — compact machine-consumption distribution

If `ADP.min.md` or any convenience template, example, integration guide, or adapter conflicts with `ADP.md`, **`ADP.md` wins**. See [`docs/MINIFIED.md`](docs/MINIFIED.md) for the compact distribution's compression contract.

## For AI coding agents

If this repository has been attached, cloned, mounted, vendored, or otherwise made available to you as development guidance:

1. Read [`AGENTS.md`](AGENTS.md).
2. Apply ADP.md's reading policy: read REQUIRED material, determine CONDITIONAL applicability, and follow every applicable normative requirement. Use [`ADP.min.md`](ADP.min.md) for context-constrained work, while consulting the full specification for applicable detail and disputes.
3. Treat `ADP.md` as the canonical protocol.
4. Apply ADP to the **target project** the user asked you to work on.
5. Do not modify this ADP repository unless the user is explicitly asking you to develop ADP itself.

A generic user prompt is:

```text
Use the Agent Development Protocol from the ADP repository available in this
workspace/context.

Read its AGENTS.md, then apply ADP.md's reading policy: read REQUIRED material, determine CONDITIONAL applicability, and follow every applicable normative requirement.

We are building:
<describe the project, users, constraints, and desired outcome>

Bootstrap and develop the target project according to ADP. Work with HIGH
autonomy inside the authorization envelope. Do not stop for routine
"continue" acknowledgements. Persist continuity state so another agent can
resume if your context ends.
```

## Ways to use ADP

### 1. Give the entire ADP repository to an agent

This is the preferred method when your coding harness can attach or mount another repository.

The root `AGENTS.md` deliberately routes the agent to `ADP.md`.

### 2. Add ADP as a Git submodule

Example:

```bash
git submodule add https://github.com/FrederikLive/ADP.git .adp/protocol
```

Then tell the target project's agent:

```text
Read .adp/protocol/AGENTS.md and .adp/protocol/ADP.md before bootstrapping
this project.
```

### 3. Copy the single portable file

Copy `ADP.md` into a new project root and point the agent directly to it.

This preserves ADP's original single-file bootstrap model.

### 4. Reference the GitHub repository

If the agent has GitHub/web access, point it to:

```text
https://github.com/FrederikLive/ADP
```

and instruct it to read `AGENTS.md` followed by `ADP.md`.

Local full or compact copies, pinned submodules, attached/mounted sources and pinned remote references are supported. Record the adopted revision/access method in AGENTS.md; compact/remote modes still need access to applicable full guidance. Do not copy both just for completeness. See [`docs/USING_ADP.md`](docs/USING_ADP.md) for detailed integration patterns.

### Explore before building

Try “Brainstorm the first release and compare two layouts. Save the alternatives without starting the app.” [Project Discovery](docs/DISCOVERY.md) works before bootstrap or alongside an existing project. During development agents proactively record worthwhile opportunities under [§39](ADP.md#39-ideas-discipline), even with Core alone. Ask “Which suggestions came from the last feature?”

### Optional ADP Helpers

Try “Show integrations for browser testing” or “Guide me through installing Open CoDesign”. Browse the [external tool index](helpers/integrations/README.md) on request. The user controls software installation separately from Helper adoption.


The agent checks local routes and triggers before loading guidance. Startup and handoff recovery skip unrelated Helpers. An absent Helper stays absent until you authorize adoption.

During interactive bootstrap, your agent conducts one project-relevant selection flow for portable Markdown Helpers (catalogue browsing and the final choice may span turns). Choose recommended, individual, browse the complete catalogue or Core-only. Selected guidance is copied to the target root's `.helpers/` and routed through AGENTS.md; irrelevant Helpers are not loaded. No installer, runtime plugin or Observatory dependency is required. Browse the [official Helper catalogue](helpers/README.md) and [Helper usage guide](docs/HELPERS.md). After bootstrap, ask "Show installed Helpers", "Show available Helpers", "Audit installed Helpers" or "Uninstall ICP" through [ADP Actions](docs/COMMANDS.md#optional-adp-helper-management--on-demand).

Helpers available at this revision (the four design additions are proposed for the next release):

| Helper | Use |
|---|---|
| [Project Discovery](helpers/project-discovery.md) | Resume research, compare prototypes and prepare decisions. |
| [Idea Capture Protocol](helpers/idea-capture.md) | Capture ideas without expanding scope. |
| [Director–Worker Loop](helpers/director-worker-loop.md) | Coordinate tasks, handoffs and independent review. |
| [External Analysis](helpers/external-analysis.md) | Supplement Core external-report reconciliation. |
| [ADP Observatory](helpers/observatory.md) | Request read-only visualization using an approved installation. |
| [Output Quality](helpers/output-quality.md) | Improve technical writing, evidence, code, tests and user-facing output. |
| [Design System](helpers/design-system.md) | Define or evolve a coherent interface using project conventions and real tasks. |
| [Modern Web Guidance](helpers/modern-web-guidance.md) | Choose web platform features against actual browser targets and accessible fallbacks. |
| [UI/UX Review](helpers/ui-ux-review.md) | Review changed user flows for usability, accessibility and visual regressions with evidence. |
| [Design Research](helpers/design-research.md) | Compare design patterns and turn evidence into testable project recommendations. |

[Choosing design Helpers](docs/HELPERS.md#choosing-design-helpers) · [Comparative study](RESEARCH/2026-12-20-DESIGN-GUIDANCE.md)

For example, ask "Install Output Quality" to adopt the selected compatible guidance, then "Audit this output using Output Quality" for a scoped read-only review. All Helpers remain optional. [Output Quality research and evaluation](RESEARCH/2026-12-18-OUTPUT-QUALITY-HELPER.md).

**2.9.0 candidate validation:** repository CI checks structure and invariants, not actual agent behaviour. The first Qwen4 evaluation found positive bootstrap/continuity results and unresolved lifecycle/quality gates; see the [evaluation reconciliation and retest plan](RESEARCH/2026-12-18-ADP-2.9.0-LOCAL-EVALUATION-RECONCILIATION.md). Release remains on hold. Use the approved candidate commit for testing (not main discovery links). See the [release evaluation plan](RESEARCH/2026-12-18-ADP-2.9.0-RELEASE-EVALUATION-PLAN.md) for behavioral evidence and the release gate.

### Updating ADP in an existing project

Ask your coding agent **"Check ADP for updates"** for a read-only comparison, **"Update ADP"** for a safe authorized integration update, or **"Migrate to ADP version X"** for a compatibility-aware migration. The [ADP Project Update Guide](docs/UPDATING_ADP.md) describes copied-file, submodule, attached and remote-reference adoption without overwriting local project instructions. It is consulted only when requested; ADP never requires routine update checks.

### ADP Actions — requests you can give a coding agent

The [ADP Actions catalogue](docs/COMMANDS.md) groups optional natural-language requests such as **"Show project status"**, **"Show project blockers"**, **"Why did we make this decision?"**, **"Check documentation consistency"**, **"What changed since the last milestone?"**, **"Check ADP for updates"**, and **"Show Observatory"**. Ask **"Show ADP Actions"** for a short overview. These are *intent examples*, not executable commands, special agent tools, mandatory background checks or replacements for the project's actual command surface.

### Optional: visualize an ADP project

[ADP-Observatory](https://github.com/FrederikLive/ADP-Observatory) is a separate, optional human-facing analyzer for ADP projects. Its Rust scanner and offline HTML dashboard run in the development executable. Experimental provenance-attested CI binaries exist, but an official installer and trusted automatic download-and-run launcher are **not yet released**. See [the Observatory usage and planned launcher guide](docs/OBSERVATORY.md). No Observatory installation or additional project metadata is required for ADP conformance.

### Optional: intelligent agent assignment

For substantial work, ADP 2.8.0 can assess a Contract's capabilities and recommend an eligible agent/model/harness within a human director's scope, budget, privacy rules and an optional resource profile. It supports truthful advisory routing and safe context/quota handoff, and it can use a harness or separately authorized orchestrator **when one actually exists**. It does not require multi-agent tools, provide API credits, switch models automatically, or run in the background by itself. See [Capability-aware agent assignment](docs/AGENT_ORCHESTRATION.md), the [example policy](examples/AGENT_POLICY.json) and its [schema](schema/agent-policy.schema.json).

## What ADP establishes

ADP defines nine core protocols and a conditional capability-aware assignment extension to delegated execution:

1. **Bootstrap Protocol** — how a new or existing repository is initialized.
2. **Autonomy Protocol** — what an agent may do without repeated approval.
3. **Work Protocol** — Project → Milestone → Workstream → Contract → Atomic Unit → Evidence.
4. **Delegated & Concurrent Execution Protocol** — when to delegate, how concurrent mutation is isolated, and how delegated results are reconciled.
5. **Verification Protocol** — how work is proven correct.
6. **Continuity Protocol** — how project state survives context windows and agent replacement.
7. **Transition Transparency Protocol** — how meaningful development boundaries are shown to humans without turning ordinary continuation into approval gates.
8. **External Analysis Intake & Reconciliation Protocol** — how external reports are independently validated, dispositioned, tracked, and verified.
9. **Escalation Protocol** — when human involvement is genuinely required.

## Repository map

```text
ADP.md                         Canonical protocol
ADP.min.md                     Compact machine-consumption distribution
AGENTS.md                      Agent entrypoint for this repository
README.md                      Human entrypoint

docs/
├── USING_ADP.md               How to consume ADP from other projects/agents
├── UPDATING_ADP.md            On-demand existing-project ADP updates
├── COMMANDS.md                ADP Actions: optional natural-language requests
├── CONFORMANCE.md             Conformance model
├── COMPATIBILITY.md           Agent/harness integration guidance
├── VERSIONING.md              Protocol versioning rules
├── GLOSSARY.md                ADP terminology
├── RESEARCH.md                Research rationale
└── WIKI.md                    Wiki source/publishing maintenance

helpers/                       Optional Markdown Helper catalogue and guidance
RESEARCH/                      Detailed research, proposals and pilot evidence
wiki/                          Version-controlled source for the GitHub Wiki
templates/                     Convenience templates derived from ADP.md
schema/work.schema.json        Optional WORK.json schema
examples/                      Example prompts and integration snippets
scripts/validate.py            Dependency-free repository validator

.github/
├── copilot-instructions.md    GitHub Copilot adapter
├── workflows/validate.yml     CI validation
└── ...                        Contribution templates
```

Maintainers can run the [offline evaluation tools](docs/EVALUATION.md) for synthetic lifecycle cases, context inventory, evidence checks and independent scoring. Target projects need no additional software.

Browse the [research archive](RESEARCH/README.md) for detailed Helper research, evaluations and general ADP studies. Research is non-normative and not a required agent read.

## Open source

ADP is released under the **MIT License**.

**Author:** Frederik Smith  
**Email:** w5zk8yjto@mozmail.com

See [`LICENSE`](LICENSE).

## Contributing

Protocol improvements are welcome.

Before proposing a normative protocol change, read:

- [`CONTRIBUTING.md`](CONTRIBUTING.md)
- [`GOVERNANCE.md`](GOVERNANCE.md)
- [`docs/VERSIONING.md`](docs/VERSIONING.md)

## Name

In this repository, **ADP always means Agent Development Protocol**. Because the acronym is not globally unique, use the full name on first reference in external writing.
