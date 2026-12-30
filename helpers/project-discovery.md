---
id: project-discovery
name: Project Discovery
version: 1.0.0
category: workflow
description: Resume research, compare prototypes and prepare decisions.
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
read_when: User explicitly requests project discovery, research continuation, prototype exploration or a discovery review.
source: https://github.com/FrederikLive/ADP
---

# Project Discovery

## Purpose

Help the user decide what to build and preserve the reasoning for a future session. Work independently. No other Helper is required. Core §39 suggestions alone do not trigger this workflow.

## Workflow

1. Identify the question, intended users, constraints and authorized output. Keep conversation-only brainstorming in chat. For an existing feature, preserve its approved behaviour and ongoing work.
2. Resume from the existing research index or relevant note. Check current decisions and evidence before repeating a study. Identify what changed since a rejection or deferral. Read only the material needed for this question.
3. Compare realistic alternatives against the same user task, including keeping the current approach. Separate observed results, external claims, assumptions and recommendations. Record sources and dates. Apply Core external-analysis intake to supplied reports.
4. When authorized to save research, preserve established paths. Start small under `RESEARCH/` if needed. Keep the original vision, options, feedback, uncertainty and next investigation easy to find. Link existing backlog items instead of duplicating them.
5. For requested prototypes, check deployment and build boundaries first. Use isolated sample data. Keep separate versions under `DESIGN/` within the research workspace when safe. Preserve predecessors and identify the origin of combined elements. Compare the same task across versions. Record tested behaviour separately from preference. Never infer approval from recency.
6. Summarize the recommended first release, tradeoffs, open decisions and proposed acceptance checks. Preserve rejected alternatives. Transfer only authorized decisions to existing product, design or architecture owners with evidence links. Continue into normal bootstrap or implementation only within existing authorization.

## Authority and verification

ADP Core controls scope and writes. Verify referenced artifacts, decision ownership, reported test results and exclusions from production delivery. Flag missing evidence. Leave the exact next investigation in the authorized note or existing continuity record. Do not install tools, activate absent Helpers or treat a prototype as a production requirement by inference.
