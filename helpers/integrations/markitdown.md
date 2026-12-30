---
id: markitdown
name: MarkItDown
version: 1.0.0
category: integration
description: Convert PDF and Word files into Markdown with an isolated Python CLI.
requires_adp: ">=2.9.0 <3.0.0"
activation: on-demand
read_when: User requests MarkItDown conversion or maintenance.
source: https://github.com/FrederikLive/ADP
---

# MarkItDown

[Official source](https://github.com/microsoft/markitdown)

## User setup

Follow Integration Manager for software changes. If absent, consult `helpers/integration-manager.md` at the approved ADP revision on request. Keep software outside the project. Give the user instructions unless they authorize agent execution.

Choose only needed extras. With uv available, resolve a compatible release on [PyPI](https://pypi.org/project/markitdown/) and replace VERSION before presenting `uv tool install 'markitdown[pdf,docx]==VERSION'`. For one use offer `uvx --from 'markitdown[pdf,docx]==VERSION' markitdown sample.pdf` outside the project. Explain cache use. Leave plugins, cloud processing and OCR off unless separately chosen.

## Authority and verification

ADP Core applies. Run `markitdown sample.pdf` on a trusted text fixture in scratch. Check a known phrase from the document in stdout. Repeat for requested formats. Empty output from scanned pages is not proof of conversion.
