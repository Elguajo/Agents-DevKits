# Skill Routing Index

<!-- Generated from skills/registry.yaml by scripts/generate_routing_index.py; do not edit manually. -->

A compact selection aid for Codex and Claude Code. The registry is the machine-readable
source of truth; each selected `SKILL.md` is the execution source of truth.
Project instructions, task-specific source of truth, and an explicit user request take precedence.

## Selection levels

- **AUTO** — select only when the task and a skill boundary match; state the selected skills briefly.
- **PROPOSE** — announce the recommended workflow and continue unless the user redirects; this is not an approval gate.
- **ASK** — do not select automatically; require an explicit user request. This tier never overrides separate safety or authorization rules.

## Index

### AUTO

| Skill | Use when |
| --- | --- |
| `product-spec` | requirements are ambiguous, broad, or incomplete |
| `ux-research` | user needs to reduce product or UX uncertainty with research, usability evidence, or a defensible research plan |
| `information-architecture` | product or site structure must be defined or revised before detailed UI implementation |
| `journey-mapping` | a persona journey, service delivery flow, empathy map, or user story map must inform prioritization or structural decisions |
| `codebase-explorer` | an existing repository must be understood before changing or debugging it |
| `project-knowledge` | recurring project facts should be recorded in a source-grounded pack without creating a new generic skill |
| `solution-architecture` | a change crosses modules, data flows, integrations, persistence, or architectural boundaries |
| `frontend-design` | visual direction must be invented or significantly shaped |
| `design-system` | the repository already has a design system, DESIGN.md, theme tokens, or established UI patterns |
| `figma-to-code` | Figma frames, nodes, screenshots, or approved references are the source of truth |
| `responsive-design` | a UI must adapt across viewport sizes or input modes |
| `motion-design` | motion materially improves interaction or visual communication |
| `debugging` | observed behavior is wrong and the root cause is unknown |
| `testing` | meaningful behavior needs automated non-browser coverage |
| `playwright-testing` | navigation, forms, browser state, network interactions, or end-to-end flows must be verified |
| `visual-qa` | rendered UI must match Figma, screenshots, DESIGN.md, or approved visual intent |
| `accessibility-review` | interactive UI needs semantic, keyboard, focus, labels, contrast, touch target, screen-reader, or reduced-motion review |
| `performance-review` | performance is a stated concern or measurements indicate a bottleneck |
| `code-review` | a completed change needs independent engineering, explicit evidence-based minimality, or separate spec-compliance and quality review |
| `security-review` | a change touches auth, authorization, secrets, untrusted input, uploads, permissions, sensitive APIs, or other security-relevant surfaces |
| `release-check` | implementation and focused reviews are complete and a change may be ready to merge, deploy, or release |
| `apply-aesthetic` | a UI needs deliberate visual character without overriding an approved reference or brand |
| `design-code` | a component or screen must be implemented in a specific framework |
| `design-component` | a UI primitive needs explicit anatomy, variants, states, tokens, and accessible interaction behavior |
| `design-qa` | a UI needs a deliberate quality-gate plan or a consolidated QA report |
| `design-review` | a design needs structured critique beyond exact reference-fidelity checking |
| `design-tokens` | design tokens need to be created, extended, audited, or migrated |
| `figma-integration` | a project needs to synchronize tokens or component variants between Figma and code |
| `token-build` | validated tokens must generate one or more platform-specific theme outputs |
| `ux-writing` | buttons, labels, errors, empty states, notifications, or other UI copy needs creation or review |
| `affine-notion-graph-sync` | the user provides a Notion page link and asks for an AFFiNE graph, canvas, mind map, flow, or block diagram |

### PROPOSE

| Skill | Use when |
| --- | --- |
| `product-readme` | a repository README needs creation, substantial editorial restructuring as a product entry point, README-specific audit, or synchronization with the current project |
| `roadmap-status` | the user asks for roadmap status, completed work, current work, or remaining work as a checkbox list, basic summary, or detailed project map |
| `project-state-change-adoption` | an established non-Progressive-Context project receives an audit, specification, implementation plan, architecture review, or substantial change request that must be reconciled into declared durable state without implementation |
| `feature-development` | a feature benefits from definition, exploration, architecture, implementation, verification, and review, or an approved implementation plan needs bounded execution handoffs |
| `exploratory-qa-audit` | a runnable product should be explored for unknown bugs, edge-case failures, broken state transitions, or runtime failures rather than checked against a predefined test case |
| `ux-usability-audit` | a real website or application must be reviewed or improved as a human user would experience it, beyond visual fidelity and functional correctness |
| `product-release-notes` | a specific version needs release notes, a release announcement, a GitHub release description, or a substantial editorial rewrite of those notes |
| `apple-quality-interface-refinement` | an existing interface already has product and design direction but feels unfinished, inconsistent, visually weak, static, or less polished than intended, especially when Apple-level clarity, restraint, or craft is requested |
| `change-impact-analysis` | a shared API, schema, persisted identifier, event contract, or core component is about to change and its consumers are unclear |
| `data-storage-review` | durable application data needs review of source of truth, growth, retention, integrity, or recovery |
| `data-migration` | a persisted schema, format, identifier, preference, or sync contract changes and existing data must survive |
| `concurrency-review` | async tasks, threads, actors, queues, jobs, event handlers, or shared mutable state create ordering or duplication risk |
| `reliability-review` | a networked, persistent, transactional, background, or multi-step workflow must survive timeouts, restarts, duplicates, or partial failure |
| `observability-review` | important failures, background jobs, integrations, or async workflows are hard to reproduce or explain |
| `privacy-review` | a change collects, derives, shares, or retains personal, behavioral, or otherwise sensitive data, including telemetry and third-party analytics |
| `api-integration-review` | the project integrates, upgrades, or replaces a third-party or cross-service API, or depends on its response shape, auth, pagination, or quota |
| `quality-constraints` | a project needs an enforceable quality bar, or a proposed change would weaken an existing quality rule, threshold, test, suppression policy, or exception process |
| `adversarial-decision-review` | a high-impact pre-implementation decision needs an independent attempt to disprove its bounded artifact and contract |
| `source-driven-implementation` | exact framework, library, platform, SDK, or API behavior determines implementation correctness and must be verified against current authoritative documentation |
| `deprecation-lifecycle` | a non-persisted API, service, feature, module, or implementation must be deprecated, consumers moved to a replacement, and active usage proven absent before removal |
| `verification-harness` | a project lacks, requests, or has drift in an agent-readable real-surface launch, drive, evidence, isolation, and cleanup contract |

### ASK

| Skill | Use when |
| --- | --- |
| `progressive-context-change-adoption` | an already active Progressive Context Kit project receives an audit, specification, implementation plan, architecture review, or substantial change request that must be reconciled into canonical state without implementation |
| `refactor` | behavior is correct but implementation is unnecessarily complex, duplicated, or difficult to maintain |
| `credit-codex-contributor` | the user explicitly requests Codex contributor attribution |
| `brandkit` | a product needs an accessible token foundation before screen-level design |
| `governance` | a token or component contract changes in a way that affects reuse, versioning, or migration |
| `image-to-code` | an image or mockup is the main visual reference for a requested UI implementation |
| `migrate-design-system` | a project must adopt, bridge, or migrate a component or token system |
| `prototype` | an uncertain product or interaction question should be tested before production implementation |
| `redesign` | an existing product UI needs deliberate quality improvement without an implicit feature rewrite |
| `project-audit` | the user explicitly asks for project-wide engineering risks, debt, or rework exposure rather than one change or one defect |
| `interdisciplinary-project-audit` | the user explicitly asks what they may not realize they should be asking before continuing development |
| `notion-markdown-workspace-sync` | the user explicitly wants Notion to be the editor for project Markdown and requests migration, import, export, or reconciliation |
| `skill-authoring` | a user asks to create, add, change, retire, remove, or turn a prompt or workflow into a reusable Agent Skill for this library, Codex, or Claude Code, or an existing skill's ownership, triggers, status, references, or handoffs must change |
