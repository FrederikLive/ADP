# Optional ADP Helpers

> This Wiki is explanatory. [ADP.md](https://github.com/FrederikLive/ADP/blob/main/ADP.md) is normative.

Helpers are optional, portable Markdown guidance. Core-only ADP is valid; all applicable Core duties remain binding whether Helpers are adopted or not.

## Choose guidance for your project

| Helper | Purpose |
|---|---|
| Idea Capture Protocol | Capture ideas without expanding current scope. |
| Director–Worker Loop | Coordinate directives, handoffs and independent review. |
| External Analysis | Supplement Core report reconciliation. |
| ADP Observatory | Request read-only visualization with an approved companion installation. |
| Output Quality | Improve evidence, technical communication and scoped engineering review. |
| Design System | Define or evolve a coherent interface using project conventions and real tasks. |
| Modern Web Guidance | Choose web platform features against actual browser targets and accessible fallbacks. |
| UI/UX Review | Review changed user flows for usability, accessibility and visual regressions with evidence. |
| Project Discovery | Resume research and compare prototypes on request. Core §39 already covers proactive suggestions. |
| Design Research | Compare design patterns and turn evidence into testable project recommendations. |

Consult the [official catalogue](https://github.com/FrederikLive/ADP/blob/main/helpers/README.md) for versions and activation. During interactive bootstrap, an agent offers relevant guidance once through a selection flow; choose none, one or several. Noninteractive bootstrap defaults to Core-only unless explicitly configured.

## Adoption and use

Approved, compatible guidance is copied byte-for-byte from an immutable source revision to target-root `.helpers/<id>.md`, with a route in the target project's AGENTS.md. On-demand Helpers require an explicit request; applicable Helpers are read only for matching authorized tasks. Missing optional guidance is not nonconformance. There is no mandatory runtime, registry, polling or automatic software installation.

For pre-release trials, resolve catalogue and guide paths at the approved candidate commit instead of assuming main has the candidate contents.

## Manage Helpers

The agent checks local routes and triggers before loading guidance. Startup and handoff recovery skip unrelated Helpers. An absent Helper stays absent until you authorize adoption.

Ask "Show installed Helpers", "Show available Helpers", "Recommend Helpers" or "Audit installed Helpers" for read-only inspection. "Install Output Quality", "Update Output Quality" and "Uninstall Output Quality" authorize scoped lifecycle work; preserve local customizations, durable records and open gates. Use does not imply installation. Removing the Observatory Helper does not remove its companion application.

See the [Helper guide](https://github.com/FrederikLive/ADP/blob/main/docs/HELPERS.md) and [ADP Actions](https://github.com/FrederikLive/ADP/blob/main/docs/COMMANDS.md#optional-adp-helper-management--on-demand). [Research archive](https://github.com/FrederikLive/ADP/tree/main/RESEARCH) is non-normative; structural CI alone does not demonstrate model behaviour or measured quality improvements.
