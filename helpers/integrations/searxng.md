---
id: searxng
name: SearXNG
version: 1.0.0
category: integration
description: Connect an existing search service for research without deploying a server.
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
read_when: User requests SearXNG research or connection maintenance.
source: https://github.com/FrederikLive/ADP
---

# SearXNG

[Official source](https://github.com/searxng/searxng)

## User setup

Follow Integration Manager for software changes. If absent, consult `helpers/integration-manager.md` at the approved ADP revision on request. Keep software outside the project. Give the user instructions unless they authorize agent execution.

Ask for an approved base URL if missing. Check the [search API](https://docs.searxng.org/dev/search_api.html) and confirm JSON support with the operator. Supply a client-side binding only if requested. Explain that queries may reach upstream engines even on self-hosted instances. Keep sensitive queries out. Leave deployment and upgrades to the operator.

## Authority and verification

ADP Core applies. With permission, request the instance's `/search` from the consuming host using `q=example&format=json`. Check HTTP success and a JSON results list. Distinguish empty results from useful search. A 403 can indicate disabled JSON. Report it without modifying the server or switching instances.
