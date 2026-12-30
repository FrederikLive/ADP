---
id: open-codesign
name: Open CoDesign
version: 1.0.0
category: integration
description: Prototype interfaces and exchange design artifacts with a desktop app.
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
read_when: User requests Open CoDesign prototyping, handoff or maintenance.
source: https://github.com/FrederikLive/ADP
---

# Open CoDesign

[Official source](https://github.com/opencoworkai/open-codesign)

## User setup

Follow Integration Manager for software changes. If absent, consult `helpers/integration-manager.md` at the approved ADP revision on request. Keep software outside the project. Give the user instructions unless they authorize agent execution.

Check for a graphical session on the designer's machine. Offer the matching [stable release](https://github.com/opencoworkai/open-codesign/releases) or supported package manager. On Linux x64 compare the AppImage hash against SHA256SUMS.txt before granting execute permission. Preserve the chosen update channel.

Use a separate workspace. Select an approved provider locally. Check endpoint reachability from the app before sending a non-sensitive brief. Do not assume headless control or model compatibility. Exchange only selected exports. Reconcile design tokens with project conventions before implementation.

## Authority and verification

ADP Core applies. Have the user create a sample screen with a distinctive heading, export HTML and confirm it renders with that heading. Report provider generation separately from export. A launch request alone proves neither.
