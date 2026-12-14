# Using ADP

The canonical protocol is `../ADP.md`.

## Preferred: attach or mount the repository
Give the agent `https://github.com/FrederikLive/ADP`, then instruct it to read `AGENTS.md`, then apply ADP.md's reading policy: read REQUIRED material, determine CONDITIONAL applicability, and follow every applicable normative requirement before bootstrapping the target project.

## Git submodule
```bash
git submodule add https://github.com/FrederikLive/ADP.git .adp/protocol
```
Then point the target agent to `.adp/protocol/AGENTS.md` and `.adp/protocol/ADP.md`. Pin a tag/commit for reproducibility.

## Single-file mode
Copy `ADP.md` into the target root and instruct the agent to apply its reading policy: read REQUIRED material, determine CONDITIONAL applicability, and follow every applicable normative requirement.

## Other adoption modes and provenance

Adopt a reviewed source via full local `ADP.md`, local `ADP.min.md` with access to applicable full guidance, pinned Git submodule, attached/mounted checkout, or pinned remote reference. A local full copy is recommended when offline self-containment matters; remote/mounted/submodule adoption does not require copying the protocol into the target root. Do not copy both distributions merely for completeness. Record actual adopted version, official source, approved immutable revision and access path/method in AGENTS.md; distinguish unknown or locally modified provenance. A compact-only or remote reference is not proof of offline access to the full protocol. If required guidance is unavailable, report the limitation and pause only affected work; never claim full conformance from an incomplete source.

Preserve byte-verified copied ADP and upstream Helper files (`ADP.md`, `ADP.min.md`, `.helpers/<id>.md`) against unintended formatter, linter auto-fix, editor save-hook, Git line-ending and clean/smudge transformations. Use scoped exclusions/attributes or other ecosystem-native controls where applicable; keep files normally tracked, preserve project-wide settings and intentional local edits. Reverify against the approved immutable source after relevant transformations, including staging/checkout when applicable. Report drift/unknown provenance honestly; do not silently restore or overwrite.

## Recommended prompt
```text
Read the ADP repository's AGENTS.md. Apply ADP.md's reading policy: read REQUIRED material, determine CONDITIONAL applicability, and follow every applicable normative requirement.
Apply the Agent Development Protocol to this target project.
Work with HIGH autonomy inside the authorization envelope.
Do not stop for routine continue acknowledgements.
Persist continuity state so a fresh agent can resume.
```

## Updating an existing ADP project

A user can ask an ADP-aware coding agent **"Check ADP for updates"**, **"Update ADP"** or **"Migrate to ADP version X"**. These have different effects: checking is read-only; updating/migrating requires comparing trusted upstream releases to the project's actual adopted source, preserving project-specific instructions, and verifying authorized changes. Read the [ADP Project Update Guide](UPDATING_ADP.md) only when requested. This works with copied protocol files, pinned submodules, attached repositories and remote references; no new manifest or periodic network check is required.

## ADP Actions — human-to-agent requests

See the [optional ADP Actions catalogue](COMMANDS.md) for natural-language requests covering status, blockers, decisions and provenance, documentation drift, milestone changes, verification, handoff, updating ADP and Observatory. Ask the agent **"Show ADP Actions"** for a short, relevant selection. These are **not** shell commands, reserved syntax, new startup instructions or required ADP work. Actual project `setup`, `check`, `test` and `build` commands remain separate.

## Optional human visualization

ADP does not require a dashboard or additional agent bookkeeping. A separate optional companion, [ADP-Observatory](https://github.com/FrederikLive/ADP-Observatory), provides a development-stage scanner and offline local HTML dashboard, with a verified-installation experience still planned. For its current prototype usage, limitations, and planned one-command launcher, see the [human-facing Observatory guide](OBSERVATORY.md). This is non-normative and need not be read during routine agent work.

## Optional Helpers
During interactive bootstrap, select relevant Helpers or Core-only; explicit prior selection and noninteractive defaults avoid extra questions. See [Helper usage](HELPERS.md) and [catalogue](../helpers/README.md). Copies are target-local and normally tracked; AGENTS.md routes relevant work. No special runtime or network access is required for Core-only.
