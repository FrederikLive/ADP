---
id: idea-capture
name: Idea Capture Protocol
version: 1.0.1
category: workflow
description: Capture candidate ideas without expanding scope.
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
read_when: User requests idea capture or backlog review.
source: https://github.com/FrederikLive/ADP
---

# Idea Capture Protocol

## Purpose and workflow
Preserve ideas, not approved scope. On explicit request, capture meaningful user intent, alternatives, rationale, source/date, constraints, tradeoffs, dependencies and open questions. Reuse docs/IDEAS.md or an existing research/ideas location; create a dated note only when useful. Never dump chats or secrets.
Reconcile against current product requirements, ADRs, Contracts, code and evidence. Keep Core IDEAS statuses candidate / accepted / deferred / rejected. Optional workflow dispositions need not become extra canonical states: needs research and proposed for decision remain candidate; duplicate may be rejected with a link to the original (or merged without losing unique intent); deferred/rejected retain their Core states; accepted requires an authorized decision. Record richer detail in rationale, not a separate state ledger. Present recommendations; do not implement merely because an idea was captured. Approved work belongs in ordinary ADP Contracts and canonical owners.
Minimal record: title, provenance, intent, problem, options, value, risks, dependencies, disposition/rationale, approved decision/Contract link if any.
Verify candidates remain distinct from accepted scope. "Use ICP for this discussion" and "Review ICP backlog" are example Actions. No new required ledger or background job.

## Authority and verification
ADP Core and established authorization remain controlling. This guidance is not a permission grant or proof of runtime capability. Preserve existing records, verify actual outcomes, report limitations, and do not load outside the activation condition.
