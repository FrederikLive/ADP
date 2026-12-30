---
id: playwright-mcp
name: Playwright MCP
version: 1.0.0
category: integration
description: Test browser interactions through an MCP client and isolated browser profile.
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
read_when: User requests Playwright MCP browser verification or maintenance.
source: https://github.com/FrederikLive/ADP
---

# Playwright MCP

[Official source](https://github.com/microsoft/playwright-mcp)

## User setup

Follow Integration Manager for software changes. If absent, consult `helpers/integration-manager.md` at the approved ADP revision on request. Keep software outside the project. Give the user instructions unless they authorize agent execution.

Check client support for stdio, Node and browser prerequisites. Use an approved exact npm release in a user-scoped client entry. Preview command `npx` with separate arguments `@playwright/mcp@VERSION`, `--headless`, `--isolated` after replacing VERSION. First run may fetch software. Disclose browser downloads and output locations. Avoid personal sessions. Profile isolation does not sandbox the server. Disconnect by removing only this entry.

## Authority and verification

ADP Core applies. From the actual client, open an approved disposable local page, click a test button and observe the expected text change. Close the session. A listed server or browser launch is insufficient.
