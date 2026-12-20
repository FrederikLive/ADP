---
id: design-system
name: Design System
version: 1.0.1
category: workflow
description: Define or evolve a coherent interface using project conventions and real tasks.
requires_adp: ">=2.9.0 <3.0.0"
activation: applicable
read_when: Establishing UI direction or materially changing shared layout, components, tokens or interaction patterns.
source: https://github.com/FrederikLive/ADP
---

# Design System

## Purpose
Make the project's own interface rules concrete enough that a successor can implement the next screen consistently. Skip routine content edits and isolated fixes that leave the system intact. Preserve supplied design direction and applicable accessibility requirements. Name a conflict if both cannot be satisfied.

## Workflow
1. Inspect the brief, docs/DESIGN.md, existing component APIs, tokens, representative screens and actual content. Identify the primary task, repeated actions, data volume, input methods, environments and costly mistakes. Separate constraints from assumptions. During an audit, propose changes only.
2. Choose a layout by what users need to keep in view. For comparison, align values, labels and units across rows. For an editor, prioritize the working surface and keep selection context accessible. For occasional guided entry, group related questions and show how to recover. For reading, establish a clear editorial hierarchy. Reuse an existing pattern when it fits. Explain one material tradeoff when introducing a new pattern.
3. Define hierarchy with placement, type roles, alignment and spacing before adding containers. Give the primary action appropriate prominence without making destructive actions easy to trigger by mistake. Reserve semantic colour for coherent meanings and pair state with words or symbols. Match density to content and input. Preserve readable targets and focus at the densest setting.
4. Map repeated decisions to existing semantic tokens, such as text-muted, surface-selected and focus-ring. Reuse the project's naming and units. Reuse component variants before creating parallel controls. Document when each variant applies, keyboard behaviour, accessible name, disabled reason when useful, feedback and recovery. Keep unique local needs local until reuse is justified.
5. Specify what persists, moves or collapses as space changes. Preserve selection, unsaved input, focus and a route back. Exercise long translated labels, enlarged text, narrow windows and realistic data. Provide an accessible way to reach displaced controls. Respect platform conventions, system preferences, safe areas and reduced motion where applicable.
6. Cover relevant loading, empty, partial, permission, error, success and stale states. Distinguish no data from no matching results. Keep input after recoverable errors. Include an action only when the user can take it.

## Focused check when relevant
Exercise a mid-edit resize with a selected record, a long label and an unsaved value such as `42,5 m`. Reopen the editor by keyboard. Check that the selected ID, draft text, unit and save or discard actions survive. Keep displaced controls reachable even when a diagram needs its own scrolling region.

## Authority and verification
ADP Core and the authorized task govern. For authorized UI work follow §§31–32 and 78. Keep durable rules in docs/DESIGN.md and actual values in the implementation's established token/component owners. Reconcile material changes and tests together. Never introduce a second design authority, mandate a framework or restyle unrelated screens. For a read-only request make no changes.

Check a representative primary flow and an adverse state against existing and new screens when available. Report what was rendered, tested or only inferred, and any unverified constraint. A static proposal can give a concrete decision, its reason and a falsifiable check. Example: when the inspector collapses, the selected cable remains highlighted and the same properties reopen without losing edits.
