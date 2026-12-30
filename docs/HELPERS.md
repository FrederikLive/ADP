# Using ADP Helpers

ADP.md remains normative. [Official catalogue](../helpers/README.md). One interactive selection flow after inspection and before scaffolding (catalogue browsing and final choice may span turns; do not re-offer after decision unless requested); recommend relevant choices, browse full list, choose none. Explicit prior selection bypasses question; noninteractive defaults Core-only; existing projects preserve selections. Offline/unavailable means continue Core, report limitation.

## Project Discovery

The [Discovery guide](DISCOVERY.md) is available before bootstrap. The [Project Discovery Helper](../helpers/project-discovery.md) supports ongoing exploration on request. No prerequisite Helpers. Use [Idea Capture](../helpers/idea-capture.md) for explicit detailed capture or backlog review when installed. Proactive §39 suggestions require neither Helper. Preserve the single backlog and its existing decisions.

## External tool integrations

Use the existing on-demand integration category. There is no installer or daemon. Example requests are in [ADP Actions](COMMANDS.md#external-tools-on-request).

1. Resolve local routes and triggers before any body reads. No new bootstrap question, implicit adoption, background checks or recursive following of links. For explicit discovery read the [tool index](../helpers/integrations/README.md) only. Match descriptions to the missing capability, prefer existing tools and offer a short list or none.
2. Resolve a unique ID across both tables. Use an existing approved route directly when known. Otherwise inspect just the selected entry at the approved revision. Use the [Integration Manager](../helpers/integration-manager.md) only for the requested software operation. Consulting approved reference guidance does not register it. If inaccessible, report unknown and continue independent work. Never substitute an unreviewed branch.
3. For explicit Helper adoption apply the normal lifecycle below. Preserve the exact source path, for example `FrederikLive/ADP@<approved-full-SHA>:helpers/integrations/repomix.md`, with local path `.helpers/repomix.md`. The manager is independently selectable. Do not copy indexes, upstream code or machine settings. For offline setup offer adoption of both selected prompts. A newer compatible catalogue can be inspected on request and separately approved at an immutable revision without changing Core.
4. Keep user-run installation as the default. Distinguish application updates, guidance updates and Core updates. A new upstream release alone changes nothing. Report tool verification for the actual host, never infer it from another developer's route. Preserve required test gates if the tool is absent.

## Format v1
One UTF-8 Markdown file named <id>.md, bounded data-only header between literal --- lines. Single-line key: value fields, no YAML tags, anchors, lists, expressions or executable metadata. Required fields: id (lowercase ASCII letters/digits/hyphens, stable filename stem), name, version (three nonnegative integer SemVer components), category (knowledge/workflow/integration), description, requires_adp (quoted lower-inclusive/upper-exclusive range such as ">=2.9.0 <3.0.0"), activation (on-demand/applicable), read_when (brief trigger), source (approved origin URL; literal local for project-owned custom guidance). Unknown or incompatible format/metadata: decline adoption, report. On-demand means explicit request; applicable means matching authorized task. Body: purpose, workflow, limits, verification and authority. No mandatory manifest or runtime parser.

## Adoption and routing
Use target-root .helpers/<id>.md for copied, compact, mounted or submodule ADP; normally track in Git under existing authority. No folder if none selected. Catalogue and featured main URLs are discovery only. For a pinned candidate or adopted revision, resolve catalogue and guides against that approved revision first; default-branch links may not yet exist or match. Report inaccessible pinned sources rather than silently switching to main. Resolve the approved release/commit to an immutable full SHA; fetch the selected file at that revision and compare installed bytes. If source or compatibility cannot be established, report and leave uninstalled. Declared URL is not authenticity. Reject duplicate IDs, unsafe paths/symlinks, mismatched versions; preserve edits. Record exact approved source commit/path or explicit local provenance in derived AGENTS.md route. Digest optional; equality does not prove authenticity.

Preserve byte-verified copied ADP and upstream Helper files (`ADP.md`, `ADP.min.md`, `.helpers/<id>.md`) against unintended formatter, linter auto-fix, editor save-hook, Git line-ending and clean/smudge transformations. Use scoped exclusions/attributes or other ecosystem-native controls where applicable; keep files normally tracked, preserve project-wide settings and intentional local edits. Reverify against the approved immutable source after relevant transformations, including staging/checkout when applicable. Report drift/unknown provenance honestly; do not silently restore or overwrite. Treat adopted protocol and upstream Helper sources as read-only during target-project work; do not run upstream maintainer scripts inside them or generate caches/bytecode there.

Example (illustrative):
```text
## Installed ADP Helpers
- idea-capture | .helpers/idea-capture.md | 1.0.1 | on-demand: explicit capture/review | FrederikLive/ADP@<approved-full-SHA>:helpers/idea-capture.md
```
Only list installed copies. Metadata owns ID/version. Preserve project-specific role/runtime/review procedures within Core and higher authority; reconcile overlap rather than replacing working implementations or duplicating their rules. Read only matching guidance; do not load whole catalogue at startup. No activation logs.

### Decide what to load

For task use and recovery, resolve local AGENTS.md routes before requesting Helper bodies. Never prefetch bodies in the same batch as route checks. Match the authorized task to the recorded trigger first. If needed, inspect only bounded local metadata after checking path safety. Skip unresolved, missing or unrelated bodies. A hash check need not expose content to the model.

1. Read the local route and wait for its result. Record the activation mode in the existing read-when field, for example `on-demand: explicit idea capture`. Existing unambiguous routes remain valid. No migration write is needed.
2. Check local registration, safe path, identity, compatibility and trigger. Use bounded header reads only where needed. If the tool can only return a whole file and eligibility is uncertain, continue under Core and report the gap when relevant.
3. Load only eligible local guidance. Independent eligible reads may run together after the decision. A request to use an absent Helper does not justify fetching its source or loading another Helper as a substitute.

An explicitly scoped source inspection, content audit, installation or update may inspect the necessary files as data under the lifecycle safeguards. This does not activate them. Prefer hashes for byte comparisons. A cold successor should recover project state without opening on-demand guidance merely because it was installed.

## Lifecycle

Use [ADP Actions](COMMANDS.md#optional-adp-helper-management--on-demand). Apply only on relevant user intent; read-only queries never imply changes. No target or adopted-source writes, including ignored scratch, caches, comparison files or logs. Prefer in-memory inspection and tools without write side effects; if unavailable, report the limitation. Separately authorized tool-owned temporary storage outside the inspected workspaces is not permission to alter them. Do not repair, quarantine or move unsafe/unknown files without explicit authorization.

### Identify and inspect
Inspect actual target root, adopted Core/version evidence, local .helpers/ and AGENTS.md. Resolve unique ID, name or known alias (ICP = idea-capture; DWL = director-worker-loop). Never use arbitrary user strings or metadata as paths or shell commands; reject unsafe paths, symlinks, duplicate IDs and ambiguous names. Clarify only consequential ambiguity. For available guidance, read the approved revision's catalogue, not every body; show its revision, cached/unavailable state, and prefer adopted Core revision. No routine polling. Offline local inspection can proceed with remote comparisons unknown. Before mutation inspect Git/worktree and routes; preserve unrelated changes and permissions. Review selected bounded v1 header, source, body, compatibility and project-specific rules. No execution of guidance during adoption, repair or audit.

### Inventory, recommendations and audit (read-only)
"Show installed Helpers" inspects local files/routes; "Show available Helpers" discovers catalogue; "Show all Helpers" compares by ID including custom entries. For audit, distinguish independent observations:
| Dimension | Example states |
|---|---|
| Local file | PRESENT, MISSING, UNSAFE, UNREADABLE |
| Route | REGISTERED, MISSING, STALE, DUPLICATE, UNKNOWN |
| Metadata | VALID, INVALID, UNSUPPORTED, UNKNOWN |
| Compatibility | COMPATIBLE, INCOMPATIBLE, UNKNOWN |
| Source comparison | MATCH, LOCALLY_MODIFIED, LOCAL_PROVENANCE, UNKNOWN |
| Available update | NEWER_COMPATIBLE, NEWER_INCOMPATIBLE, NO_NEWER_FOUND, UNKNOWN |

These are examples, not a required serialized schema. Presence is not registration or activation. Compare bytes to recorded approved source when accessible; offline/no trusted baseline means UNKNOWN, not MATCH or LOCALLY_MODIFIED. An alternate source requires explicit authorization and verified exact repository, full commit SHA and file path/bytes. Never search or borrow from other agents’ or projects’ workspaces, even if a discovered clone claims the same SHA. Do not infer update availability from an untrusted or unreachable baseline. A modification may be intentional. A digest or source URL is not authentication; compatible metadata is not proof of compliance. Do not infer agent behavior or tokens. Show paths, evidence, uncertainty and recommended next steps; no repairs unless requested. Recommendations consider existing role/tooling overlap and may recommend none.

### Install / adopt
Resolve selected compatible Helper and approved immutable source. If identical and correctly routed, report unchanged with zero target/source writes; if local file or route conflicts, reconcile safely rather than duplicate or overwrite. Retrieve selected guidance, compare installed bytes to pinned source, register one accurate route with provenance, verify both. If a partial write occurs, preserve work, report incomplete state and reconcile or safely roll back only affected authorized changes. Modify only the selected .helpers file and matching AGENTS.md route (including necessary directory creation/removal); no unrelated documentation, evidence or status changes unless separately requested. No manifest, runtime install or background task.

### Update / reinstall
Check updates read-only. Compare local bytes, recorded approved baseline and intended approved target (same version but changed bytes is a content/provenance difference, not automatically a version upgrade). Update all evaluates installed Helpers independently and skips unsafe/incompatible/uncertain items. Reinstall uses recorded revision by default, not latest. Preserve local changes; if a safe merge or replacement is uncertain, retain files and request the needed decision. Merged customizations record actual local provenance and retained source reference without claiming byte equality. Do not replace custom guidance with unrelated official copies. Reconcile route/version/pin only after successful adoption, verify file/route and report skipped/failed/unchanged/updated. No unattended update or rollback of unrelated work.

### Remove / uninstall
Identify exact file and route; inspect current usage, local edits, unresolved gates and references. Explicit scoped removal may proceed within Core authority without redundant confirmation; if preservation cannot be established, leave affected guidance untouched and report why. Preserve unique local edits and unrelated files. Remove only selected .helpers/<id>.md and matching route (or stale matching route when file already absent); remove an empty generated directory only if safe, never unknown entries. Keep ideas, Contracts, directives, handoffs, reports, verification evidence and open review/ownership gates. Do not uninstall any companion application. Verify resulting file/route state, relevant references and durable evidence; report changed/unchanged or unresolved. Reinstall is separate authorization.

### Use / create
Read installed compatible guidance only when its trigger matches authorized task; explicit use qualifies for on-demand guidance, not authority to override rules. If missing, incompatible, invalid or unsafe, do not activate or use as authoritative; report the state, offer separate adoption if useful and continue independent Core work. An explicit informational request to inspect or explain a non-installed Helper may read its approved source as data only, not activate it, install it, or bypass the route. An audit request using a missing Helper is not such inspection; perform the underlying audit under Core if authorized and label it accordingly. Create custom local Markdown for requested scope with unique ID, compatible metadata, explicit local origin and accurate registration when adopted. Local v1 header may use source: local and record explicit local provenance in the route; official upstream distribution remains subject to official-source checks. No publication, dependencies, runtime permissions or separate policy database.

### Completion
Verify actual changed paths, local file/route correspondence, metadata, source evidence where available, preserved user edits/records and unresolved gates. Report exact scope and limitations. Core migration does not imply Helper migration. Observatory may consume existing metadata, but never requires new records or performs these mutations itself.

## Choosing design Helpers

All four work independently. For a pinned project, confirm the approved source revision actually contains the selected file. They are separate from the initial five-Helper release candidate. Selecting an ADP integration does not install or activate any third-party skill.

| If the task is… | Select | Example |
|---|---|---|
| Decide shared interface behaviour | [Design System](../helpers/design-system.md) | Define how a selected item survives a narrow layout in docs/DESIGN.md. |
| Choose a browser capability | [Modern Web Guidance](../helpers/modern-web-guidance.md) | Evaluate a filter drawer for our supported engines using approved local guides. |
| Verify a material UI change | [UI/UX Review](../helpers/ui-ux-review.md) | Audit keyboard recovery after a failed save. Report untested states. |
| Compare competing approaches on explicit request | [Design Research](../helpers/design-research.md) | Compare inline and stepwise validation for our users. |

Only activate matching installed guidance. A request to install Design Research is separate from a request to conduct a study. Preserve Core obligations without any Helper. Output Quality covers general evidence and clarity. Reuse an existing review and avoid running two checklists for the same finding. For evidence and proposed trials see the [design guidance study](../RESEARCH/2026-12-20-DESIGN-GUIDANCE.md).
