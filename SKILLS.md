# Skill Catalog & Field Notes

This is the canonical human-readable registry for the skills in this repository.

Use it to answer four questions quickly:

1. **What does this skill own?**
2. **When should I use it?**
3. **Where did it come from?**
4. **What should it hand off to instead of doing itself?**

For machine-readable metadata, see [`skills/registry.yaml`](skills/registry.yaml). For precedence and collision rules, see [`docs/skill-boundaries.md`](docs/skill-boundaries.md).

## Reading the catalog

- **Origin: local** — maintained in this repository.
- **Origin: vendored** — copied from an upstream project; check the skill's `SOURCE.md` and license before modifying or redistributing it.
- **Tooling: optional** — the skill can still provide workflow guidance without the tool, but becomes stronger when that tool is available.
- **Invocation, triggers, and capabilities** — `skills/registry.yaml` separates `user`/`model` invocation from declarative trigger expressions. [`capabilities/registry.yaml`](capabilities/registry.yaml) defines portable requirement and fallback semantics. They guide routing but do not replace agent judgment or project instructions.
- **Completion evidence** — orchestration and review skills report decisions, affected artifacts, checks actually performed, results, and remaining risks. Expert review is not a substitute for objective checks.
- A skill owns one primary concern. If the task crosses concerns, prefer a handoff instead of expanding one skill until it overlaps everything else.
- **Status** — `active` is the current stable owner. `experimental` marks a skill introduced by the v0.2 skills migration; it is routed at `PROPOSE` or `ASK` and should be exercised on real work before promotion.
- **Progressive references** — a skill's `references/` files are scenario-specific protocols. They are declared in `skills/registry.yaml` with the trigger that justifies loading them, and must not be read by default.

## Quick registry

| Skill | Owns | Origin | Best paired with |
|---|---|---|---|
| `product-spec` | Product intent, scope, states, acceptance criteria | local | `solution-architecture` |
| `ux-research` | Decision-oriented UX research plans and evidence synthesis | local adaptation | `product-spec`, `journey-mapping` |
| `information-architecture` | Navigation, content hierarchy, route semantics, user flows | local adaptation | `design-system`, `solution-architecture` |
| `journey-mapping` | Evidence-aware experience and service maps | local adaptation | `ux-research`, `product-spec` |
| `codebase-explorer` | Understanding existing implementation and constraints | local | `solution-architecture`, `debugging` |
| `project-knowledge` | Source-grounded project-specific factual references | local | `design-system`, `solution-architecture` |
| `product-readme` | Product README presentation, onboarding, audit, and sync | local (experimental) | `codebase-explorer`, `project-knowledge` |
| `roadmap-status` | Evidence-backed basic or detailed checkbox presentation of roadmap state | local (experimental) | `project-knowledge`, `project-audit` |
| `progressive-context-change-adoption` | Reconcile new evidence into an active PCK project's canonical state | local (experimental) | `project-audit`, `solution-architecture` |
| `project-state-change-adoption` | Reconcile new evidence into a non-PCK project's declared planning state | local (experimental) | `project-audit`, `solution-architecture` |
| `affine-notion-graph-sync` | Read-only Notion to self-hosted AFFiNE Edgeless Canvas imports | local | `data-storage-review`, `reliability-review` |
| `notion-markdown-workspace-sync` | Human-invoked Notion ↔ project Markdown sync | local (experimental) | `affine-notion-graph-sync`, `reliability-review` |
| `solution-architecture` | Technical approach and implementation boundaries | local | `codebase-explorer`, `feature-development` |
| `feature-development` | Orchestration of non-trivial feature work | local | relevant specialists only |
| `frontend-design` | Visual concept and art direction | vendored: Anthropic | `design-system`, `responsive-design`, `motion-design` |
| `apply-aesthetic` | Token-aware visual direction | adapted: plugin87 | `design-tokens`, `design-code` |
| `brandkit` | New-product visual foundation | adapted: plugin87 | `design-tokens`, `token-build` |
| `design-tokens` | Semantic token architecture | adapted: plugin87 | `token-build`, `design-component` |
| `design-component` | Reusable component contract | adapted: plugin87 | `design-code`, `accessibility-review` |
| `design-code` | Token-driven framework UI | adapted: plugin87 | `visual-qa`, `playwright-testing` |
| `design-qa` | UI evidence matrix and coverage | adapted: plugin87 | specialist QA/review skills |
| `design-review` | Expert UI-quality assessment | adapted: plugin87 | `redesign`, `release-check` |
| `figma-integration` | Figma/code token and variant parity | adapted: plugin87 | `figma-to-code`, `design-tokens` |
| `governance` | Design-system compatibility and deprecation | adapted: plugin87 | `design-tokens`, `release-check` |
| `image-to-code` | Safe screenshot-to-UI reconstruction | adapted: plugin87 | `design-code`, `visual-qa` |
| `migrate-design-system` | Role-based UI-system migration | adapted: plugin87 | `design-tokens`, `design-code` |
| `prototype` | Lowest-useful fidelity and validation plan | adapted: plugin87 | `product-spec`, `feature-development` |
| `redesign` | Audit-first UI improvement | adapted: plugin87 | `design-review`, `visual-qa` |
| `token-build` | Reproducible token-platform outputs | adapted: plugin87 | `design-tokens`, `release-check` |
| `ux-writing` | Inclusive, state-aware interface language | adapted: plugin87 | `design-code`, `accessibility-review` |
| `design-system` | Reuse of existing tokens, components and UI conventions | local | `frontend-design`, `figma-to-code` |
| `figma-to-code` | Translating supplied Figma/reference intent into code | local | Figma tooling, `design-system`, `visual-qa` |
| `responsive-design` | Cross-viewport layout/content/interaction behavior | local | `frontend-design`, `visual-qa` |
| `motion-design` | Purposeful UI motion and interaction timing | local | `frontend-design`, `performance-review` |
| `apple-quality-interface-refinement` | Preservation-first craft refinement of an existing UI | local (experimental) | `redesign`, `visual-qa` |
| `debugging` | Evidence-based root-cause diagnosis and bug fixing | local | `codebase-explorer`, `testing` |
| `refactor` | Behavior-preserving structural cleanup | local | `testing`, `code-review` |
| `testing` | Unit/integration/regression coverage | local | `debugging`, `release-check` |
| `verification-harness` | Project-local real-surface proof harness and feature map | reconstructed from pstack (experimental) | `testing`, `playwright-testing`, `release-check` |
| `playwright-testing` | Browser functional/E2E verification | local | Playwright/browser tooling, `visual-qa` |
| `visual-qa` | Visual fidelity and visible regression checking | local | browser/screenshots, `figma-to-code` |
| `accessibility-review` | Accessibility audit/remediation | local | `playwright-testing`, `release-check` |
| `exploratory-qa-audit` | Discovery of unknown functional defects in a runnable product | local (experimental) | `debugging`, `playwright-testing` |
| `ux-usability-audit` | Human-centered usability and interaction logic | local (experimental) | `accessibility-review`, `playwright-testing` |
| `performance-review` | Evidence-based performance diagnosis | local | profiling/browser tooling, `release-check` |
| `code-review` | Correctness, regressions, maintainability review | local | `security-review`, `release-check` |
| `security-review` | Security and trust-boundary review | local | `code-review`, `release-check` |
| `quality-constraints` | Durable project-specific quality contract | local (experimental) | `testing`, `release-check` |
| `adversarial-decision-review` | Bounded fresh-context challenge of a pre-implementation decision | local (experimental) | `solution-architecture`, `code-review` |
| `source-driven-implementation` | Current authoritative grounding for version-sensitive implementation | local (experimental) | `api-integration-review`, `testing` |
| `privacy-review` | Personal-data minimization, flow, and retention | local (experimental) | `security-review`, `data-storage-review` |
| `api-integration-review` | Consumed contract of an API the project does not control | local (experimental) | `reliability-review`, `security-review` |
| `release-check` | Final evidence-based ship/no-ship gate | local | all relevant verification skills |
| `product-release-notes` | Version-specific release narrative and upgrade communication | local (experimental) | `release-check`, `product-readme`, `data-migration` |
| `change-impact-analysis` | Blast radius of a proposed change | local (experimental) | `solution-architecture`, `data-migration` |
| `data-storage-review` | Durable data health, growth, retention, recovery | local (experimental) | `data-migration`, `performance-review` |
| `data-migration` | Safe persisted schema/format transitions | local (experimental) | `testing`, `release-check` |
| `deprecation-lifecycle` | Non-persisted service/API/feature/module retirement | local (experimental) | `change-impact-analysis`, `data-migration` |
| `concurrency-review` | Concurrency, ordering, cancellation, shared state | local (experimental) | `debugging`, `testing` |
| `reliability-review` | Failure, retry, idempotency, recovery semantics | local (experimental) | `debugging`, `observability-review` |
| `observability-review` | Production diagnoseability of failures | local (experimental) | `debugging`, `security-review` |
| `project-audit` | Breadth-first technical health orchestration | local (experimental) | `codebase-explorer`, specialist reviews |
| `interdisciplinary-project-audit` | Cross-discipline blind-spot discovery | local (experimental) | `project-audit`, `product-spec` |
| `skill-authoring` | Procedure for adding, changing, or retiring a skill here | local (experimental) | `project-knowledge` |
| `credit-codex-contributor` | Safe GitHub attribution workflow for Codex | local utility | none |

---

## Product and architecture

### `product-spec`

**Path:** [`skills/product-spec/SKILL.md`](skills/product-spec/SKILL.md)  
**Origin:** local  
**Use when:** an idea is vague, broad, missing states, edge cases, constraints, or acceptance criteria.  
**Produces:** a concise implementation-ready definition of **what** should exist and **why**.  
**Take from it:** scope framing, non-goals, states, edge cases, acceptance criteria.  
**Do not take from it:** framework choices, database schema, component architecture, visual direction.  
**Handoff:** `solution-architecture` once behavior is defined.

### `ux-research`

**Path:** [`skills/ux-research/SKILL.md`](skills/ux-research/SKILL.md)<br>
**Origin:** local adaptation; [source note](skills/ux-research/SOURCE.md)<br>
**Use when:** a product or UX decision needs behavior evidence, an interview or
usability-test plan, or synthesis of existing research.<br>
**Produces:** the lightest defensible method, sourced findings when evidence is
provided, and a decision handoff.<br>
**Important:** a research plan or inference is never presented as evidence that
participants were contacted or research occurred.<br>
**Handoff:** `product-spec`, `information-architecture`, `journey-mapping`, or
`prototype`.

### `information-architecture`

**Path:** [`skills/information-architecture/SKILL.md`](skills/information-architecture/SKILL.md)<br>
**Origin:** local adaptation; [source note](skills/information-architecture/SOURCE.md)<br>
**Use when:** navigation, content hierarchy, route semantics, labels, or user
flows must be decided before detailed UI implementation.<br>
**Produces:** a structural model tied to existing routes, layouts, content, and
growth constraints.<br>
**Do not use it for:** visual direction, component implementation, or general
software architecture.<br>
**Handoff:** `design-system`, `design-code`, `product-spec`, or
`solution-architecture`.

### `journey-mapping`

**Path:** [`skills/journey-mapping/SKILL.md`](skills/journey-mapping/SKILL.md)<br>
**Origin:** local adaptation; [source note](skills/journey-mapping/SOURCE.md)<br>
**Use when:** an end-to-end persona journey, service flow, empathy map, or user
story map must inform prioritization.<br>
**Produces:** an evidence-aware map with moments of truth, owned opportunities,
and a next decision.<br>
**Important:** assumptions remain labelled; a map is a decision tool, not proof
of user research.<br>
**Handoff:** `ux-research`, `product-spec`, `information-architecture`, or
`solution-architecture`.

### `codebase-explorer`

**Path:** [`skills/codebase-explorer/SKILL.md`](skills/codebase-explorer/SKILL.md)  
**Origin:** local  
**Use when:** an existing repository must be understood before changing it.  
**Produces:** relevant entry points, data flow, dependencies, conventions, similar implementations, and constraints.  
**Take from it:** factual understanding of **how the system works now**.  
**Do not take from it:** the future architecture decision.  
**Handoff:** `solution-architecture` for design decisions; `debugging` for an observed defect.

### `project-knowledge`

**Path:** [`skills/project-knowledge/SKILL.md`](skills/project-knowledge/SKILL.md)<br>
**Origin:** local<br>
**Use when:** recurring repository facts need a concise, durable reference for
other skills without making a new generic skill.<br>
**Produces:** a project-local knowledge pack with declared source paths,
verified facts, inferences, and open questions.<br>
**Take from it:** source-grounded extraction and provenance for local design
systems, APIs, or implementation conventions.<br>
**Do not use it to:** invent behavior, duplicate a project instruction, or keep
execution history.<br>
**Handoff:** `design-system`, `figma-to-code`, `design-code`, or
`solution-architecture` once the factual reference is ready.

### `product-readme`

**Path:** [`skills/product-readme/SKILL.md`](skills/product-readme/SKILL.md)<br>
**Origin:** local; [source note](skills/product-readme/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Owns:** repository README presentation, onboarding, auditing, and
synchronization grounded in current project evidence.<br>
**Use when:** a repository README needs creation, substantial editorial
restructuring as a product entry point, README-specific audit, or synchronization
with the current project.<br>
**Produces:** a project-fit README or audit with a clear first-use path,
verified commands and release claims, useful badges, privacy-checked accessible
media, documentation routes, and observed verification. Local wide/narrow
rendering is checked when tools permit; it is not proof of publication.<br>
**Do not use it for:** isolated typo, spelling, badge, or link fixes; general
documentation, agent instructions, contribution/security guides, API reference,
or docs sites; isolated image-path fixes or translation alone; landing-page
implementation, application UI design, security remediation, or reusable
artifact-template packaging; product changes made to justify README claims.<br>
**Handoff:** `codebase-explorer` for repository understanding;
`project-knowledge` for durable recurring internal facts. Related:
`project-audit` for broad technical health review.

### `roadmap-status`

**Path:** [`skills/roadmap-status/SKILL.md`](skills/roadmap-status/SKILL.md)<br>
**Origin:** local; [source note](skills/roadmap-status/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Use when:** the user wants an existing project's completed, current, blocked,
and remaining work shown as a checkbox roadmap, summary, or detailed project
map.<br>
**Produces:** a source-grounded basic or detailed nested roadmap using `[x]`
for complete, `[>]` for in progress, and `[ ]` for incomplete work. Unless the
user already specified depth, it uses the runtime's native basic/detailed choice
UI when available and a checklist fallback otherwise; detailed output includes
referenced ADRs, canonical unfinished tasks, acceptance gates, and queued phases.<br>
**Do not use it to:** invent requirements, choose an architecture, or create a
new priority backlog from discovery.<br>
**Handoff:** `project-knowledge` for missing or conflicting project status;
`solution-architecture` for a new technical plan; `project-audit` for risk
discovery and prioritization.

### `progressive-context-change-adoption`

**Path:** [`skills/progressive-context-change-adoption/SKILL.md`](skills/progressive-context-change-adoption/SKILL.md)<br>
**Origin:** local adaptation of PCK project-state research; [source note](skills/progressive-context-change-adoption/SOURCE.md)<br>
**Status:** experimental; `ASK` routing, `user` invocation only<br>
**Use when:** an already active Progressive Context Kit project receives an
audit, specification, implementation plan, architecture review, or substantial
change request that must be reconciled into canonical project state without
implementation.<br>
**Produces:** a disposition for material findings, minimal canonical PCK state
updates, dependency-ordered future work, exactly one active phase, and an
implementation handoff.<br>
**Do not use it to:** discover audit findings, initially adopt PCK, choose a
material direction, implement a phase, or merely display roadmap status.<br>
**Handoff:** `project-audit` for discovery; `product-spec` or
`solution-architecture` for a material decision; `project-knowledge` for a
recurring factual reference; PCK's execution workflow after adoption.

### `project-state-change-adoption`

**Path:** [`skills/project-state-change-adoption/SKILL.md`](skills/project-state-change-adoption/SKILL.md)<br>
**Origin:** local adaptation; [source note](skills/project-state-change-adoption/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Use when:** a non-PCK project with declared durable planning owners receives
an audit, specification, implementation plan, architecture review, or
substantial change request that must be reconciled without implementation.<br>
**Produces:** classified findings, minimal updates to the project's declared
planning sources, dependency-ordered work, and an implementation handoff.<br>
**Do not use it to:** invent a planning system, adopt PCK state, discover an
audit, choose a material direction, implement code, or present roadmap status.<br>
**Handoff:** `progressive-context-change-adoption` for PCK; `project-audit` for
discovery; `product-spec` or `solution-architecture` for a decision;
`project-knowledge` for facts; `roadmap-status` for presentation.

### `affine-notion-graph-sync`

**Path:** [`skills/affine-notion-graph-sync/SKILL.md`](skills/affine-notion-graph-sync/SKILL.md)<br>
**Origin:** local<br>
**Use when:** the user provides a Notion page URL and asks for an AFFiNE
graph, canvas, mind map, flow, or block diagram.<br>
**Produces:** a deterministic Edgeless Canvas in self-hosted AFFiNE, with
explicit link edges, local ignored blueprint/state, and validation evidence.<br>
**Do not use it to:** store data in AFFiNE Cloud, invent relationships from
prose, or delete/reseed user-owned canvas state during a conflict.<br>
**Handoff:** `data-storage-review` for durable-data concerns or
`reliability-review` for failure, retry, and recovery semantics.

### `notion-markdown-workspace-sync`

**Path:** [`skills/notion-markdown-workspace-sync/SKILL.md`](skills/notion-markdown-workspace-sync/SKILL.md)<br>
**Origin:** local; [source note](skills/notion-markdown-workspace-sync/SOURCE.md)<br>
**Status:** experimental; `ASK` routing, `user` invocation only<br>
**Use when:** the user explicitly wants Notion to be the editor for a project's
Markdown working documents and requests a migration or on-demand sync.<br>
**Produces:** mapped Notion pages, a local sync map, and a conflict-aware result
without claiming real-time synchronization.<br>
**Do not use it to:** upload binary deliverables, create a background sync
service, or import a Notion graph into AFFiNE.<br>
**Handoff:** `affine-notion-graph-sync` for a graph; `reliability-review` for
background recovery semantics; `data-storage-review` for durable sync state.

### `solution-architecture`

**Path:** [`skills/solution-architecture/SKILL.md`](skills/solution-architecture/SKILL.md)  
**Origin:** local adaptation; [source note](skills/solution-architecture/SOURCE.md)<br>
**Use when:** a non-trivial change crosses modules, data flows, integrations, persistence, or architectural boundaries.  
**Produces:** the smallest coherent technical approach, affected boundaries, risks, implementation order, and verification strategy.  
**Take from it:** technical decision-making and trade-offs.  
**Do not take from it:** product scope or visual art direction.  
**Pairs well with:** `codebase-explorer`, then `feature-development` or direct implementation.

### `feature-development`

**Path:** [`skills/feature-development/SKILL.md`](skills/feature-development/SKILL.md)  
**Origin:** local adaptation; [source note](skills/feature-development/SOURCE.md)<br>
**Use when:** a feature needs several phases and more than one specialist skill, or an approved plan needs bounded execution handoffs and recovery.
**Produces:** an orchestrated path from definition through implementation and verification.
**Take from it:** sequencing, specialist selection, optional task-owned execution briefs, and an explicit unattended decision trail only for long-running work.
**Important:** it is an **orchestrator**, not a super-skill. It should not mechanically invoke every skill or override specialist boundaries.

### `change-impact-analysis`

**Path:** [`skills/change-impact-analysis/SKILL.md`](skills/change-impact-analysis/SKILL.md)<br>
**Origin:** local; [source note](skills/change-impact-analysis/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** a shared API, schema, persisted identifier, event contract, or core
component is about to change and its consumers are unclear.<br>
**Produces:** confirmed consumers, hidden coupling, risk classification, a
proportionate primary-safety proof level, and containment or sequencing steps.<br>
**Take from it:** blast radius grounded in real references and data paths.<br>
**Do not take from it:** the technical approach itself, or the change.<br>
**Handoff:** `solution-architecture` for the approach; `data-migration` for a
persisted transition.

---

## Data

### `data-storage-review`

**Path:** [`skills/data-storage-review/SKILL.md`](skills/data-storage-review/SKILL.md)<br>
**Origin:** local; [source note](skills/data-storage-review/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** durable application data needs review of its source of truth,
growth, retention, cleanup, integrity, or recovery expectations.<br>
**Produces:** a storage map, retention and growth risks, and integrity or
recovery concerns.<br>
**Take from it:** health of data at rest and in normal read/write use.<br>
**Do not use it to:** execute a schema transition, or tune a measured slowdown.<br>
**Handoff:** `data-migration` for transitions; `performance-review` for measured
symptoms.

### `data-migration`

**Path:** [`skills/data-migration/SKILL.md`](skills/data-migration/SKILL.md)<br>
**Origin:** local; [source note](skills/data-migration/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** a persisted schema, format, identifier, preference, or sync
contract changes and existing user data must survive.<br>
**Produces:** a migration plan, invariants, compatibility matrix, rollback
strategy, and tests against representative legacy data.<br>
**Take from it:** backward compatibility and mixed-version safety.<br>
**Do not use it to:** claim a migration is complete without legacy-data tests.<br>
**Handoff:** `testing` for coverage; `release-check` for the ship decision.

---

## Frontend and design

### `frontend-design`

**Path:** [`skills/frontend-design/SKILL.md`](skills/frontend-design/SKILL.md)  
**Origin:** vendored from Anthropic  
**Upstream metadata:** [`skills/frontend-design/SOURCE.md`](skills/frontend-design/SOURCE.md)  
**License:** retained in the skill directory.  
**Use when:** visual direction must be invented or significantly shaped.  
**Produces:** distinctive art direction, typography, palette, layout concept, visual signature, and design critique.  
**Take from it:** aesthetic reasoning and anti-template design guidance.  
**Do not use it to:** reinterpret approved Figma/reference designs.  
**Handoff:** `design-system` for implementation consistency; `responsive-design` and `motion-design` for their specific concerns.

### UX/UI extension

The following 15 skills are local adaptations of the capability boundaries in [`plugin87/ux-ui-agent-skills`](https://github.com/plugin87/ux-ui-agent-skills), pinned at the revision and declared-MIT notice in [`third_party/plugin87-ux-ui-agent-skills/`](third_party/plugin87-ux-ui-agent-skills/). Each has a local [`SOURCE.md`](skills/apply-aesthetic/SOURCE.md) and uses the same portable registry, capability, and evidence contracts as every other skill.

| Skill | Use when | Boundary / handoff |
| --- | --- | --- |
| `apply-aesthetic` | visual direction is unresolved | direction only → `design-tokens` / `design-code` |
| `brandkit` | a new product needs an accessible visual foundation | generated targets → `token-build` |
| `design-tokens` | token roles or themes must change | platform outputs → `token-build` |
| `design-component` | a reusable UI element needs a complete contract | implementation → `design-code` |
| `design-code` | approved UI intent needs framework code | visual/a11y/browser checks → specialists |
| `design-qa` | UI evidence must be planned or consolidated | it coordinates; it does not replace reviewers |
| `design-review` | independent UI-quality critique is needed | exact reference fidelity → `visual-qa` |
| `figma-integration` | Figma/code tokens or variants must stay aligned | direct implementation → `figma-to-code` / `design-code` |
| `governance` | design-system compatibility or deprecation is at stake | implementation → tokens/components |
| `image-to-code` | a screenshot or mockup is the visual source | protected assets are substituted; fidelity → `visual-qa` |
| `migrate-design-system` | systems need a semantic crosswalk and rollout | implementation → tokens/components/code |
| `prototype` | a product question should be tested before build | research/external sharing requires authorization |
| `redesign` | a working UI needs an audit-first improvement | behavior remains preserved by default |
| `token-build` | token source must produce platform artifacts | dependency/CI changes remain project decisions |
| `ux-writing` | UI copy needs creation or review | implementation and a11y effects → specialists |

### `design-system`

**Path:** [`skills/design-system/SKILL.md`](skills/design-system/SKILL.md)  
**Origin:** local  
**Use when:** the repository already has tokens, components, variants, themes, patterns, or `DESIGN.md`.  
**Produces:** implementation aligned with the existing design system.  
**Take from it:** component reuse rules, token discipline, consistency checks.  
**Do not use it to:** invent the art direction.  
**Conflict rule:** explicit new design intent wins over generic old defaults; do not silently force old tokens when the design system itself is intentionally changing.

### `figma-to-code`

**Path:** [`skills/figma-to-code/SKILL.md`](skills/figma-to-code/SKILL.md)  
**Origin:** local  
**Optional tooling:** Figma MCP/plugin or equivalent design-context access.  
**Use when:** Figma, frames, nodes, screenshots, or another approved reference is the source of truth.  
**Produces:** repository-native production UI matching the supplied design intent.  
**Take from it:** mapping reference structure/assets/states to existing components.  
**Do not use it to:** invent a replacement visual direction.  
**Handoff:** `visual-qa` after implementation.

### `responsive-design`

**Path:** [`skills/responsive-design/SKILL.md`](skills/responsive-design/SKILL.md)  
**Origin:** local  
**Use when:** layout, typography, navigation, content priority, density, or interactions must adapt across viewport sizes.  
**Produces:** deliberate responsive behavior rather than a single mobile breakpoint patch.  
**Take from it:** breakpoint reasoning, fluid behavior, touch/overflow/content-priority rules.  
**Handoff:** `visual-qa` for rendered verification.

### `motion-design`

**Path:** [`skills/motion-design/SKILL.md`](skills/motion-design/SKILL.md)  
**Origin:** local  
**Use when:** transitions, micro-interactions, scroll effects, or signature motion materially improve the interaction.  
**Produces:** purposeful motion with timing, reduced-motion behavior, and performance constraints.  
**Take from it:** interaction intent, timing, easing, hierarchy of motion.  
**Do not use it to:** animate everything by default.  
**Handoff:** `performance-review` if runtime cost becomes material.

### `apple-quality-interface-refinement`

**Path:** [`skills/apple-quality-interface-refinement/SKILL.md`](skills/apple-quality-interface-refinement/SKILL.md)<br>
**Origin:** local; [source note](skills/apple-quality-interface-refinement/SOURCE.md)<br>
**Status:** experimental<br>
**Preferred tooling:** rendering or browser access to the running interface.<br>
**Use when:** an existing interface already has product and design direction but
feels unfinished, inconsistent, visually weak, static, or less polished than
intended, especially when Apple-level clarity, restraint, or craft is requested.<br>
**Produces:** an evidence-classified current-interface model, a prioritized
refinement plan with an explicit scope guard, and the implemented in-scope
refinement verified through a render and critique loop.<br>
**Take from it:** preservation-first refinement, Apple HIG as a quality benchmark
rather than a visual template, reference-guided improvement, and before/after
visual iteration.<br>
**Do not use it to:** invent greenfield art direction, change the existing visual
direction, replace an approved Figma source of truth, own a design-system
rewrite, or duplicate specialist accessibility, responsive, motion, or visual-QA
work.<br>
**Handoff:** `frontend-design` for new art direction; `redesign` for
direction-changing rework; `design-system` for system-wide token or component
changes; `responsive-design` and `motion-design` when those concerns become
primary; `visual-qa` for final visual evidence; `accessibility-review`,
`playwright-testing`, and `performance-review` for their specialist checks.

---

## Implementation quality

### `debugging`

**Path:** [`skills/debugging/SKILL.md`](skills/debugging/SKILL.md)  
**Origin:** local  
**Use when:** observed behavior is incorrect and the root cause is unknown.  
**Produces:** reproduction, evidence, hypothesis, root cause, focused fix, regression verification.  
**Take from it:** disciplined diagnosis instead of random edits.  
**Do not confuse with:** `refactor`, which must preserve behavior.

### `refactor`

**Path:** [`skills/refactor/SKILL.md`](skills/refactor/SKILL.md)  
**Origin:** local  
**Use when:** behavior is correct but internal structure is unnecessarily complex, duplicated, or difficult to maintain.  
**Produces:** incremental behavior-preserving cleanup with verification.  
**Take from it:** safe structural simplification.  
**Do not use it to:** hide feature changes or bug fixes inside a "cleanup".

### `concurrency-review`

**Path:** [`skills/concurrency-review/SKILL.md`](skills/concurrency-review/SKILL.md)<br>
**Origin:** local; [source note](skills/concurrency-review/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** async tasks, threads, actors, queues, jobs, event handlers, or
shared mutable state create ordering, duplication, or cancellation risk.<br>
**Produces:** the concrete interleaving that causes each failure, the affected
state, a minimal synchronization fix, and a test strategy.<br>
**Take from it:** race reasoning backed by a plausible execution path.<br>
**Do not use it to:** report speculative races, or to solve everything with a
global lock.<br>
**Handoff:** `debugging` for an evidence-based fix; `reliability-review` for
retry and recovery semantics.

---

## Testing and QA

### `testing`

**Path:** [`skills/testing/SKILL.md`](skills/testing/SKILL.md)  
**Origin:** local  
**Use when:** meaningful behavior needs unit, integration, or regression coverage.  
**Produces:** focused tests at the cheapest reliable layer.  
**Take from it:** behavior-oriented test selection.  
**Do not use it to:** duplicate the same scenario at every test layer.  
**Handoff:** browser E2E behavior → `playwright-testing`.

### `verification-harness`

**Path:** [`skills/verification-harness/SKILL.md`](skills/verification-harness/SKILL.md)<br>
**Origin:** reconstructed from `cursor/plugins` pstack (MIT); [source note](skills/verification-harness/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Use when:** a project lacks, requests, or has drift in a cold-readable
real-surface launch, drive, evidence, isolation, and cleanup contract.<br>
**Produces:** a project-local harness, concise user-observable feature map, and
an observed proof status or honest limitation.<br>
**Do not use it to:** implement tests/E2E automation, diagnose broken product
behavior, or make a final release decision.<br>
**Handoff:** durable coverage → `testing` / `playwright-testing`; product defect
→ `debugging`; final aggregation → `release-check`.

### `playwright-testing`

**Path:** [`skills/playwright-testing/SKILL.md`](skills/playwright-testing/SKILL.md)  
**Origin:** local  
**Optional tooling:** Playwright/browser automation.  
**Use when:** real browser flows, navigation, forms, browser state, network interactions, or end-to-end behavior must be verified.  
**Produces:** browser-level evidence and reproducible E2E checks.  
**Take from it:** functional browser verification.  
**Do not confuse with:** `visual-qa`, which owns whether the rendered UI looks right.

### `visual-qa`

**Path:** [`skills/visual-qa/SKILL.md`](skills/visual-qa/SKILL.md)  
**Origin:** local  
**Optional tooling:** browser rendering, screenshots, reference images.  
**Use when:** implemented UI must be compared against Figma, screenshots, `DESIGN.md`, or approved visual intent.  
**Produces:** visible discrepancy findings and evidence-driven iteration.  
**Take from it:** spacing, hierarchy, typography, overflow, breakpoint and visual-regression checks.  
**Do not use it to:** invent a new design because the reviewer personally prefers one.

### `accessibility-review`

**Path:** [`skills/accessibility-review/SKILL.md`](skills/accessibility-review/SKILL.md)  
**Origin:** local  
**Use when:** interactive UI needs semantic HTML, keyboard, focus, labeling, contrast, touch target, screen-reader, or reduced-motion review.  
**Produces:** accessibility-specific findings and remediation.  
**Take from it:** accessibility audit discipline.  
**Do not use it to:** broadly redesign unrelated visual choices.

### `exploratory-qa-audit`

**Path:** [`skills/exploratory-qa-audit/SKILL.md`](skills/exploratory-qa-audit/SKILL.md)<br>
**Origin:** local; [source note](skills/exploratory-qa-audit/SOURCE.md)<br>
**Status:** experimental<br>
**Preferred tooling:** browser or runtime access to the running product.<br>
**Use when:** a runnable product should be actively exercised to find defects
nobody has reported yet: edge cases, broken state transitions, interrupted
operations, persistence problems, or runtime and network failures.<br>
**Produces:** reproduced defect reports with expected/actual, evidence, severity,
confidence, and an explicit list of what was not covered.<br>
**Take from it:** charter-based exploration, variation heuristics, the
reproduction protocol, and consequence-based triage.<br>
**Do not use it to:** diagnose root causes, write regression automation, judge
usability, or claim a condition was tested when the environment could not
produce it.<br>
**Handoff:** `debugging` for root cause and repair; `playwright-testing` or
`testing` for regression coverage of a confirmed defect; `ux-usability-audit`
when the behavior is correct but confusing; `release-check` for the ship
decision.<br>
**Pairs as:** `exploratory-qa-audit` asks whether the product works correctly;
`ux-usability-audit` asks whether it is understandable and usable.

### `ux-usability-audit`

**Path:** [`skills/ux-usability-audit/SKILL.md`](skills/ux-usability-audit/SKILL.md)<br>
**Origin:** local; [source note](skills/ux-usability-audit/SOURCE.md)<br>
**Status:** experimental<br>
**Preferred tooling:** browser access to the running product.<br>
**Use when:** a real website or application must be reviewed or improved as a
human user would experience it, beyond visual fidelity and functional
correctness.<br>
**Produces:** usability findings with evidence, severity, and confidence, plus
the smallest high-confidence interaction improvements when improvement is
authorized.<br>
**Take from it:** journey walkthroughs, state coverage, affordance and microcopy
review, and reference-guided interaction decisions.<br>
**Do not use it to:** decide the navigation model, run a broad redesign, replace
an accessibility audit, or present expert observation as user research.<br>
**Handoff:** `accessibility-review` for accessibility criteria;
`playwright-testing` for functional verification; `information-architecture` for
a structural change; `redesign` for broad rework.

### `performance-review`

**Path:** [`skills/performance-review/SKILL.md`](skills/performance-review/SKILL.md)  
**Origin:** local  
**Optional tooling:** browser profiler, framework profiler, bundle analysis, metrics.  
**Use when:** performance is a stated concern or evidence indicates a bottleneck.  
**Produces:** measured diagnosis and prioritized fixes.  
**Take from it:** evidence-based performance work.  
**Do not use it to:** propose speculative rewrites without measurements.

---

## Review and release

### `quality-constraints`

**Path:** [`skills/quality-constraints/SKILL.md`](skills/quality-constraints/SKILL.md)<br>
**Origin:** local adaptation of `addyosmani/agent-skills`; [source note](skills/quality-constraints/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Use when:** a project needs a machine-checkable quality bar, or a proposed
change would weaken its thresholds, tests, suppressions, or exception process.<br>
**Produces:** a project-owned contract, observed baseline/ratchets, explicit
exceptions, and evidence that the bar was not weakened to pass.<br>
**Do not use it to:** implement tests, configure a CI provider in isolation, or
make the release decision.<br>
**Handoff:** `testing` for coverage; specialists for their dimensions;
`release-check` for final evidence.

### `adversarial-decision-review`

**Path:** [`skills/adversarial-decision-review/SKILL.md`](skills/adversarial-decision-review/SKILL.md)<br>
**Origin:** local adaptation of `addyosmani/agent-skills`; [source note](skills/adversarial-decision-review/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Use when:** a high-impact decision needs one fresh-context attempt to disprove
its bounded artifact and contract before implementation.<br>
**Produces:** reconciled adversarial findings, a decision, and a bounded stop
condition or explicit unavailable limitation.<br>
**Do not use it to:** choose the architecture, review completed code, or spawn
recursive reviewers.<br>
**Handoff:** `solution-architecture` for the approach; `code-review` for the
implemented diff.

### `source-driven-implementation`

**Path:** [`skills/source-driven-implementation/SKILL.md`](skills/source-driven-implementation/SKILL.md)<br>
**Origin:** local adaptation of `addyosmani/agent-skills`; [source note](skills/source-driven-implementation/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Use when:** exact framework, library, platform, SDK, or API behavior must be
verified against current authoritative documentation before implementation.<br>
**Produces:** version and source evidence, a documented pattern, compatibility
decision, and explicit unverified limitations.<br>
**Do not use it to:** do generic research or review a provider contract.<br>
**Handoff:** `api-integration-review` for a provider’s consumed contract;
`testing` for behavior verification.

### `code-review`

**Path:** [`skills/code-review/SKILL.md`](skills/code-review/SKILL.md)  
**Origin:** local adaptation; [source note](skills/code-review/SOURCE.md)<br>
**Use when:** a completed change needs correctness, regression, maintainability, error handling, type, meaningful quality review, explicit over-engineering review, or separate spec-compliance and quality passes.<br>
**Produces:** confidence-weighted actionable findings.  
**Take from it:** defect-oriented review, not stylistic churn.  
**Optional:** an independent multi-model protocol only when explicitly requested
or project-required and external sharing is authorized.
**Handoff:** security-sensitive findings → `security-review`.

### `security-review`

**Path:** [`skills/security-review/SKILL.md`](skills/security-review/SKILL.md)  
**Origin:** local  
**Use when:** a change touches authentication, authorization, secrets, untrusted input, trust boundaries, uploads, sensitive APIs, permissions, or other security-relevant surfaces.  
**Produces:** threat-focused security findings and mitigations.  
**Take from it:** security-specific review.  
**Do not use it to:** fill a report with general style and maintainability opinions.

### `release-check`

**Path:** [`skills/release-check/SKILL.md`](skills/release-check/SKILL.md)  
**Origin:** local  
**Use when:** implementation and focused reviews are complete and the change may be ready to merge/deploy/release.  
**Produces:** `SHIP`, `SHIP WITH KNOWN RISKS`, or `NO-SHIP`, backed by checks actually run or authoritatively observed.  
**Take from it:** final evidence aggregation and release gating.  
**Do not use it to:** redo architecture, design, implementation, pretend unavailable checks passed, or write editorial release notes (use `product-release-notes`).

### `product-release-notes`

**Path:** [`skills/product-release-notes/SKILL.md`](skills/product-release-notes/SKILL.md)<br>
**Origin:** local adaptation of user-supplied personal skill; [source note](skills/product-release-notes/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Owns:** editorial release narrative and user upgrade communication for a specific software version.<br>
**Use when:** a version needs release notes, a release announcement, a GitHub release description, or a substantial editorial rewrite.<br>
**Produces:** source-grounded notes with user outcomes, upgrade actions, compatibility and known limits, verified links, observed checks, and explicit publication status.<br>
**Do not use it for:** README onboarding (`product-readme`), ship/no-ship verification (`release-check`), migration design/execution (`data-migration`), routine changelog upkeep, isolated fixes, translation alone, product fixes, packaging/signing, or release-pipeline execution. Preparing text does not authorize publication, tag movement, or asset changes.<br>
**Handoff:** `product-readme` for product overview; `release-check` for requested readiness verification; `data-migration` for missing upgrade/compatibility contracts.

### `deprecation-lifecycle`

**Path:** [`skills/deprecation-lifecycle/SKILL.md`](skills/deprecation-lifecycle/SKILL.md)<br>
**Origin:** local adaptation of `addyosmani/agent-skills`; [source note](skills/deprecation-lifecycle/SOURCE.md)<br>
**Status:** experimental; `PROPOSE` routing<br>
**Use when:** a non-persisted service, API, feature, or module must be retired
only after consumers migrate to a proven replacement and active use is absent.<br>
**Produces:** consumer migration/rollback plan, replacement and usage evidence,
and removal readiness.<br>
**Do not use it to:** transition persisted data/schema compatibility or merely
discover the blast radius.<br>
**Handoff:** `change-impact-analysis` for discovery; `data-migration` for
persisted transitions; `release-check` for final removal readiness.

### `reliability-review`

**Path:** [`skills/reliability-review/SKILL.md`](skills/reliability-review/SKILL.md)<br>
**Origin:** local; [source note](skills/reliability-review/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** a networked, persistent, transactional, background, or multi-step
workflow must survive timeouts, restarts, cancellation, duplicate delivery, or
partial failure.<br>
**Produces:** failure scenarios, current behavior, inconsistency risk,
recommended recovery semantics, and verification.<br>
**Take from it:** what happens when the happy path does not hold.<br>
**Do not use it to:** diagnose an already observed defect, or optimize latency.<br>
**Handoff:** `debugging` for a reproducible failure; `observability-review` when
the failure would be invisible.

### `observability-review`

**Path:** [`skills/observability-review/SKILL.md`](skills/observability-review/SKILL.md)<br>
**Origin:** local; [source note](skills/observability-review/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** production failures, background jobs, integrations, or async
workflows are hard to reproduce or explain.<br>
**Produces:** diagnostic blind spots, the minimum additional signals worth
adding, and the privacy or noise trade-offs they carry.<br>
**Take from it:** whether a real failure could be understood after the fact.<br>
**Do not use it to:** justify more logging as an end in itself, or to log secrets
and unnecessary personal data.<br>
**Handoff:** `debugging` once a defect becomes reproducible; `security-review`
when diagnostic output exposes sensitive data.

### `privacy-review`

**Path:** [`skills/privacy-review/SKILL.md`](skills/privacy-review/SKILL.md)<br>
**Origin:** local; [source note](skills/privacy-review/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** a change collects, derives, shares, or retains personal,
behavioral, or otherwise sensitive data, including telemetry, analytics, crash
reporting, and third-party SDKs.<br>
**Produces:** a per-field inventory with the purpose that justifies it, the
flows that leave the system, and minimization, retention, or consent findings by
severity.<br>
**Take from it:** whether the data should exist at all, and for how long.<br>
**Do not use it to:** analyze attack paths, judge durable-storage health, or
issue a legal conclusion.<br>
**Handoff:** `security-review` for access and exposure; `data-storage-review`
for retention mechanics; `data-migration` when existing records must shrink.

### `api-integration-review`

**Path:** [`skills/api-integration-review/SKILL.md`](skills/api-integration-review/SKILL.md)<br>
**Origin:** local; [source note](skills/api-integration-review/SOURCE.md)<br>
**Status:** experimental<br>
**Use when:** the project integrates, upgrades, or replaces an API it does not
control, or relies on that provider's response shape, auth, pagination, or
quota.<br>
**Produces:** contract mismatches against the provider's current documentation,
auth and quota assumptions, provider-change exposure, and findings by
severity.<br>
**Take from it:** what breaks when the provider, not the project, changes.<br>
**Do not use it to:** define retry and idempotency semantics, review credential
storage, or design an interface the project owns on both sides.<br>
**Handoff:** `reliability-review` for behavior on failure or throttling;
`security-review` for credentials and untrusted responses; `testing` for
contract fixtures.

---

## Project audits

### `project-audit`

**Path:** [`skills/project-audit/SKILL.md`](skills/project-audit/SKILL.md)<br>
**Origin:** local; [source note](skills/project-audit/SOURCE.md)<br>
**Status:** experimental; `ASK` routing, explicit request only<br>
**Use when:** the user asks for project-wide engineering risks, debt, or rework
exposure rather than one change or one defect.<br>
**Produces:** evidence-backed findings by severity, the specialist handoffs it
used, and a Now/Next/Later technical roadmap.<br>
**Take from it:** breadth-first discovery of where deeper review is justified.<br>
**Do not use it to:** replace specialist depth, produce a lint report, or
implement broad fixes during discovery.<br>
**Optional protocol:** compare with analogous solutions only after establishing
the repository baseline; use external sources as evidence, never as a feature
checklist or a mandate to copy an implementation.<br>
**Handoff:** the specialist owner for each deep dive.

### `interdisciplinary-project-audit`

**Path:** [`skills/interdisciplinary-project-audit/SKILL.md`](skills/interdisciplinary-project-audit/SKILL.md)<br>
**Origin:** local; [source note](skills/interdisciplinary-project-audit/SOURCE.md)<br>
**Status:** experimental; `ASK` routing, explicit request only<br>
**Use when:** the owner wants to know what they may not realize they should be
asking, across product, UX, engineering, operations, data, and business.<br>
**Produces:** risks and blind spots, improvements, opportunities,
simplifications, and a Now/Next/Later/Avoid roadmap.<br>
**Take from it:** cross-discipline blind spots grounded in the actual product.<br>
**Do not use it to:** generate a generic feature wishlist, or to change the
project during the audit.<br>
**Handoff:** `project-audit` for technical depth; `product-spec` once a direction
is chosen.

---

## Utility

### `skill-authoring`

**Path:** [`skills/skill-authoring/SKILL.md`](skills/skill-authoring/SKILL.md)<br>
**Origin:** local; [source note](skills/skill-authoring/SOURCE.md)<br>
**Status:** experimental; `ASK` routing, `user` invocation only<br>
**Use when:** a prompt, workflow, or external idea is proposed as a skill here,
or an existing skill's ownership, triggers, status, references, or handoffs must
change.<br>
**Produces:** an accept, absorb, or reject decision plus the complete set of
registry, catalog, boundary, and eval changes the decision requires.<br>
**Take from it:** the decision path, behavior-evaluation protocol, explicit
post-run learning for recurring failures, and the exact file set the gate verifies.<br>
**Do not use it to:** do product work in a consuming repository, detect existing
overlap by reading, or promote a skill to `active` without real use.<br>
**Important:** `invocation` is `user` only, so this maintenance capability is
never selected inside a project that consumes the library.<br>
**Handoff:** `project-knowledge` when the candidate is really a project fact
pack; `change-impact-analysis` when the change alters consumer behavior.

### `credit-codex-contributor`

**Path:** [`skills/credit-codex-contributor/SKILL.md`](skills/credit-codex-contributor/SKILL.md)  
**Origin:** local utility  
**Use when:** the user explicitly wants Codex to appear in GitHub's Contributors list through a co-authored commit.  
**Produces:** one safe empty attribution commit and push under strict repository-state rules.  
**Take from it:** the exact attribution workflow only.  
**Do not generalize it to:** README credits, other contributors, history rewrites, or unrelated Git operations.

---

## How to add notes for a new skill

When adding a new skill, add it to both this file and [`skills/registry.yaml`](skills/registry.yaml). Record at least:

- name and path
- category
- primary responsibility
- origin/provenance
- use-when trigger
- what it produces
- important non-goals
- optional/required tooling
- handoffs / related skills
- status (`active`, `experimental`, `deprecated`)

If imported from upstream, also add a `SOURCE.md` next to the skill with repository, path, revision, retrieval date, local modifications, and license notes.

## Maintenance rule

`SKILL.md` is the authority for execution instructions. This catalog is the authority for **discovery, provenance, relationships, and human/AI navigation**. If they disagree, fix the catalog rather than silently changing the skill's runtime behavior here.
