---
id: director-worker-loop
name: Director–Worker Loop
version: 1.0.0
category: workflow
description: Coordinate directives, handoffs and independent review.
requires_adp: ">=2.9.0 <3.0.0"
activation: applicable
read_when: Authorized Director–Worker collaboration is active or requested.
source: https://github.com/FrederikLive/ADP
---

# Director–Worker Loop

## Purpose and modes
A designated Lead Programmer (AI Director here) coordinates one or more eligible Workers. Human Owner is the human director in Core terminology; retain reserved authority and historical role meaning. Start with manual Directives/Handoffs. Assisted/native/external operation requires actual authorized harness capability; no scheduler, daemon, model switch or API is implemented here.

## Cycle
1. Lead reconciles canonical intent, Contracts, continuity, actual Git baseline/branch/PR lineage and open gates.
2. Issue bounded Directive: ID/revision, issuer, baseline SHA, objective/rationale, Contract IDs, allowed/out-of-scope work, dependencies, owned mutation surfaces, acceptance/checks/evidence, escalation and continuation conditions. Use Core Execution Briefs for assignments.
3. Hard eligibility precedes ranking: authority, privacy, budget, tools/context/resources, isolation, independence. Choose smallest sufficient topology; no fixed model roles or silent paid fallback. Separate writable worktrees/checkouts or serialize; coordinate shared DB/ports/migrations.
4. Workers inspect baseline and constraints, execute bounded work, verify, preserve unlanded state and submit Handoff with actual executor/model/harness, branch/base/result SHA, changed files, criteria-to-evidence, checks/environment/results, failures/NOT RUN/NOT AVAILABLE, limitations, decisions, next action.
5. Lead independently reconciles exact source revisions, diff, criteria and evidence. Worker claims provisional; verify integrated revision; do not self-close independent gates. Risk-based review cadence.
6. Record ACCEPTED / CHANGES_REQUESTED / PARTIALLY_ACCEPTED / BLOCKED / ESCALATE_TO_HUMAN, reviewer/independence, exact reviewed SHA, proof, remaining gates and next action. Acceptance does not authorize merge/deploy/spend.
7. Continue next eligible authorized Contract or targeted remediation; preserve blockers and independent work.

## Artifacts and recovery
Reuse Contract evidence and continuity; optional docs/directives/D01.md and docs/handoffs/D01-H01.md for substantial cycles, not parallel product truth. Separate decision identifiers. Keep optional WORK.json recovery facts current; no live queue logs. Crash or provider failure: preserve work, eligible authorized successor cold-starts, avoid non-idempotent replay. Stale Handoffs are evidence, not authoritative updates. Autonomous concurrent runtimes must enforce exclusive coordination ownership and fencing at real side-effect boundaries; Markdown alone does not enforce them.
Historical proposal: https://github.com/FrederikLive/ADP/blob/proposal/director-worker-loop-plugin/plugins/director-worker-loop.md

## Authority and verification
ADP Core and established authorization remain controlling. This guidance is not a permission grant or proof of runtime capability. Preserve existing records, verify actual outcomes, report limitations, and do not load outside the activation condition.
