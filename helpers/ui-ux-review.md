---
id: ui-ux-review
name: UI/UX Review
version: 1.0.1
category: workflow
description: Review changed user flows for usability, accessibility and visual regressions with evidence.
requires_adp: ">=2.9.0 <3.0.0"
activation: applicable
read_when: Reviewing a UI or verifying a material change to navigation, interaction, shared components or user-facing states.
source: https://github.com/FrederikLive/ADP
---

# UI/UX Review

## Purpose
Check whether someone can complete the affected task, recognize the outcome and recover from failure. Scale the review to the change and risk. Reuse existing checks. Skip backend-only work with no user-facing effect.

## Workflow
1. Identify the user, starting state, intended outcome, relevant project design rules and supported environments. Choose a realistic success path, a likely failure and a recovery. Define the expected outcome before inspecting the result. For a small fix concentrate on the changed behaviour and nearest regression risk.
2. Identify available evidence. Source can establish markup and logic. Screenshots can show visible hierarchy or clipping at that capture size. Only an exercised interaction demonstrates the observed behaviour on that setup. Automated checks cover their tested rules. Claim usability testing with people only when that occurred.
3. Inspect the path in order. Check that the first useful action is discoverable, labels match user terminology, selection and progress are clear, and consequences are visible. Try cancel, retry or back where meaningful. Inspect blocked, loading, empty, success and error states that apply. Verify that errors identify the affected input, preserve work and offer recovery. For irreversible actions use a safe fixture or stop before the effect.
4. Check realistic content at narrow and wide sizes, enlarged text, long labels and relevant themes. Look for clipped controls, incoherent grouping, hidden actions, detached units, misleading status colours and disruptive movement. A diagram may require two-dimensional navigation while surrounding controls still need to reflow.
5. Exercise keyboard-only navigation, visible and unobscured focus, logical order, dismissal, return focus and absence of traps. Inspect names, roles, values, messages, contrast, non-colour cues, pointer target spacing and reduced motion. For dragging, check a single-pointer alternative and keyboard access separately. Inspect assistive technology behaviour when genuinely available. Apply platform guidance and the project's stated WCAG version and level with applicable exceptions.
6. Compare against the previous behaviour where possible. Prioritize blocked completion, data loss and inaccessible actions above friction or cosmetic preferences. Report each material issue once with location, reproduction, expected versus actual outcome, impact, evidence, uncertainty and smallest useful correction. Identify strengths only when they help preserve an important behaviour.

## Focused check when relevant
For page changes, inspect the main landmark, descriptive page heading and heading order. Check for clipped controls inside containers even when the document width fits. For a return path, record the starting item, focused control and scroll position, then compare them after dismissal. For batch actions verify selected versus filtered counts and unchanged records after cancellation. A click alone proves no outcome. Label proposed reproductions separately from observed failures.

## Authority and verification
ADP Core governs. An audit is read-only with no target writes, repairs, installs, real submissions or side effects. Use authorized existing tools and safe fixtures only. Avoid exposing personal data in captures. For authorized fixes repeat the failing path and an adjacent path. Name tested sizes, inputs and environments where known. Mark unavailable checks honestly. Do not certify accessibility, browser coverage or user preference from a screenshot, code scan or automated score. If nothing actionable was found, state the tested scope and remaining limits.
