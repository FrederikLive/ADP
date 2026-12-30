---
id: repomix
name: Repomix
version: 1.0.0
category: integration
description: Pack a small selection of repository files for model context using npm.
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
read_when: User requests Repomix packing or maintenance.
source: https://github.com/FrederikLive/ADP
---

# Repomix

[Official source](https://github.com/yamadashy/repomix)

## User setup

Follow Integration Manager for software changes. If absent, consult `helpers/integration-manager.md` at the approved ADP revision on request. Keep software outside the project. Give the user instructions unless they authorize agent execution.

Resolve the approved npm version and Node requirements. For temporary use in a clean scratch directory containing only selected copies, substitute VERSION in `npx repomix@VERSION --include "src/**/*.ts" --stdout`. Confirm the glob and shell for the user. This downloads executable code and can retain an npm cache. Exclude credentials, private data and generated files. No publication or model upload is implied.

## Authority and verification

ADP Core applies. Pack a fixture with src/example.ts and an unrelated text file. Confirm the selected marker appears and the unrelated marker does not. Review output size before adding context.
