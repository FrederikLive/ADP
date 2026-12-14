---
id: external-analysis
name: External Analysis
version: 1.0.0
category: workflow
description: Supplement Core external report reconciliation.
requires_adp: ">=2.9.0 <3.0.0"
activation: applicable
read_when: An external report or audit is being reconciled.
source: https://github.com/FrederikLive/ADP
---

# External Analysis

## Purpose
Supplement Core External Analysis Intake & Reconciliation, never replace it. Core trust, source preservation, original filename, naming/storage, dispositions, traceability, authorization and verification remain mandatory wherever applicable.

## Practical workflow
Identify report content regardless of filename. Preserve exact original filename/path and unchanged source if authorized and safe; follow Core collision-safe naming and separate reconciliation record, never archive secrets indiscriminately. Establish target revision, scope, environment and source reliability.
For each finding record source locator, claim, actual code/test/doc evidence, confidence/limits, Core disposition (CONFIRMED, PARTIALLY CONFIRMED, REJECTED, ALREADY RESOLVED, DUPLICATE, DEFERRED, UNRESOLVED), rationale, authorized Contract/action, verification and remaining risk. Prioritize actual impact/dependencies, not report order. Do not treat recommendations as permission. Verify focused fixes and integrated state, update canonical owners; record unresolved/deferred findings and exact next action.
Example, not evidence: F-01 | report line | inspected source at SHA | CONFIRMED | rationale | Contract C012 | targeted test VERIFIED | integration NOT RUN.

## Authority and verification
ADP Core and established authorization remain controlling. This guidance is not a permission grant or proof of runtime capability. Preserve existing records, verify actual outcomes, report limitations, and do not load outside the activation condition.
