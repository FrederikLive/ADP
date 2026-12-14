# Research Rationale for ADP

**Author:** Frederik Smith  
**Email:** w5zk8yjto@mozmail.com  
**License:** MIT

> The normative protocol is `../ADP.md`.

ADP addresses recurring AI coding failure modes: repeated human "continue" prompts, context loss, architectural drift, weak verification, fragmented planning, poor handoff, and opaque autonomous progress.

Its core model treats the repository as durable project memory and the agent session as replaceable execution capacity. Stable canonical knowledge is separated from ephemeral operational state. Work is structured as Project → Milestone → Workstream → Contract → Atomic Unit → Evidence. Soft checkpoints persist progress without demanding acknowledgement; hard checkpoints are reserved for genuine authority/safety boundaries.

Transition Transparency complements autonomy rather than weakening it. At meaningful Contract or Milestone boundaries, a concise Transition Brief exposes the completed outcome, verification state, current milestone, next recommended phase, rationale, first action, and execution state. Human-scale direction is persisted in STATUS.md while agent-scale resume instructions remain in CONTINUITY.md. This avoids both silent autonomous drift and repetitive permission prompts.

ADP remains vendor-, language-, framework-, and harness-neutral. Future empirical work should compare intervention frequency, completion rates, verification quality, bootstrap quality, and cross-agent handoff performance.


## Delegated and concurrent execution rationale

ADP 2.5.0 adds a deliberately small execution layer for environments that can run more than one coding agent. The change was motivated by a gap between ADP's existing ability to describe parallel Workstreams and its previous lack of normative rules for safely executing parallel mutation.

Review of orchestration-oriented systems, including [FirstMate](https://github.com/kunchenguid/firstmate), highlighted several generalizable behaviors: isolate concurrent writers, give delegated workers explicit bounded briefs, distinguish investigation from mutation authority, reconcile worker claims before accepting them, and preserve unlanded work during cleanup/recovery. ADP adopts those protocol-level principles without adopting FirstMate's runtime architecture, terminology, terminal backends, watchers, queues, or harness-specific machinery.

The optimization target remains the same: maximize correct completion of the user's intended product with low unnecessary intervention and low context overhead. Therefore direct single-agent execution remains the default when it is sufficient. Delegation is recommended only when independence, parallelism, specialization, review separation, or context partitioning provides a material advantage.

Execution Briefs are projections rather than new sources of truth. This preserves ADP's one-owner-per-fact discipline while giving a worker enough product rationale to avoid the delegation “telephone game,” where a technically correct subtask can drift from the user's actual goal.

Concurrent mutation isolation and reconciliation address two distinct failure modes: workspace collision while work is in flight, and false confidence after a worker reports completion. Isolation prevents agents from overwriting or testing against one another's partial changes; reconciliation prevents a worker's self-report from becoming authoritative without comparison to the Contract, canonical documents, actual artifacts, and evidence.

Future empirical work should compare direct versus delegated execution on completion quality, elapsed time, token/context cost, conflict rate, intervention rate, verification defects, and recovery after worker/session failure.


## Capability-aware assignment and resource-policy rationale (2.8.0)

A model-vendor label is not a durable project role; the same Contract may span providers, context windows, and sessions. Existing ADP delegation, Authorization Envelope, and cold-start continuity already solve much of the handoff problem. ADP 2.8.0 makes assignment and failover policy explicit while avoiding a mandatory orchestrator.

Eligibility must precede scoring: permissions, paid access, confidentiality, context/tool requirements and mandatory review are not negotiable weights. Quota telemetry can be absent or stale; a subscription's usage allowance is not an API payment authorization. Evidence from actual Contract outcomes is more meaningful than generic marketing rankings. Stable policy is optional; runtime provider health, session identifiers, and rapidly changing quotas should not pollute canonical project truth.

The distinct `advisory`, `harness_native` and `external` modes avoid false portability guarantees. A request router can choose an API model, but cannot independently preserve files, command side effects, reviewer independence or the lifecycle of an entire coding session. A future reference orchestrator may add these runtime features without turning them into mandatory ADP dependencies.

## Historical rationale formerly embedded in Section 83

This bootstrap is based on the following broad conclusions from current coding-agent and software-engineering guidance:

1. A concise repository-level agent instruction file is useful as an operational entry point.
2. `AGENTS.md` is increasingly used as a cross-agent repository instruction convention.
3. Hierarchical/local instructions are useful when a subtree genuinely has specialized rules.
4. Vendor-specific instruction files should be adapters, not divergent full copies.
5. Large persistent context files consume agent attention and should stay concise.
6. Machine-enforceable rules belong in formatters, linters, compilers, tests, and CI.
7. Architecture decision records preserve historical reasoning better than bloating current-state architecture docs.
8. Git should be used as the primary recovery mechanism for intentionally deleted tracked source.
9. Unknown untracked user files deserve stronger protection than ordinary tracked obsolete code.
10. Product intent, architecture, quality strategy, current state, and future ideas are distinct concerns and should not share one undifferentiated Markdown log.

Useful public references that informed this standard include:

- AGENTS.md open convention: https://agents.md/
- OpenAI Codex AGENTS.md guidance: https://developers.openai.com/codex/agent-configuration/agents-md
- Anthropic Claude Code project memory/instruction guidance: https://code.claude.com/docs/en/memory
- GitHub Copilot repository custom instructions: https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot
- Cursor rules guidance: https://cursor.com/docs/context/rules
- Gemini CLI project context: https://geminicli.com/docs/cli/gemini-md/
- Microsoft ADR guidance: https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record
- OWASP Secrets Management Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
- Git restore/history documentation: https://git-scm.com/docs/git-restore
- Twelve-Factor App principles: https://12factor.net/

- OpenAI, "Harness engineering: leveraging Codex in an agent-first world":
  https://openai.com/index/harness-engineering/
- OpenAI, "An open-source spec for Codex orchestration: Symphony":
  https://openai.com/index/open-source-codex-orchestration-symphony/
- OpenAI, "A practical guide to building agents":
  https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
- OpenAI, "Running Codex safely at OpenAI":
  https://openai.com/index/running-codex-safely/
- Anthropic, "Effective harnesses for long-running agents":
  https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Anthropic, "Scaling Managed Agents: Decoupling the brain from the hands":
  https://www.anthropic.com/engineering/managed-agents
- Gemini CLI, project context hierarchy:
  https://geminicli.com/docs/cli/gemini-md/

These references are background rationale.

Future coding agents do NOT need to browse them during ordinary work unless the relevant convention has changed or verification is necessary.

---


## Helper modularization
Research: https://github.com/FrederikLive/ADP/pull/12. Candidate 2.9 preserves prior applicable obligations and compresses illustrative templates and historical rationale. Behavioral benchmarks remain future work.
