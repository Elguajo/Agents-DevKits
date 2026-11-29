# Skill Boundaries and Handoffs

This document prevents skills from competing for the same responsibility.

## Precedence

1. Explicit user request
2. Repository/project instructions (`AGENTS.md`, `CLAUDE.md`, `agents-devkits.yaml`, project docs)
3. Task-specific source of truth (for example Figma, approved screenshots, API contract)
4. Existing project conventions/design system
5. Generic guidance inside these skills

A skill must not override a higher-precedence source.

## Selection levels

The generated [`ROUTING.md`](ROUTING.md) is a compact index derived from the
registry; it never replaces the registry or a selected `SKILL.md`.

- `AUTO` selects a skill only when its trigger and ownership boundary both fit.
- `PROPOSE` announces the recommended workflow and continues unless the user redirects; it is not an approval gate.
- `ASK` requires an explicit user request before selection.

These levels govern candidate selection only. They never replace authorization,
safety checks, or higher-precedence project instructions.

## Responsibility map

| Skill | Primary responsibility | Handoff / boundary |
|---|---|---|
| `product-spec` | Define what/why, scope, states, acceptance criteria | Technical design → `solution-architecture` |
| `ux-research` | Plan research or synthesize user evidence for a decision | Journey/service map → `journey-mapping`; product scope → `product-spec` |
| `information-architecture` | Decide navigation, hierarchy, route semantics, and structural flows | UI implementation → `design-system` / `design-code`; technical modules → `solution-architecture` |
| `journey-mapping` | Map a cross-touchpoint user/service scenario to prioritize decisions | Research design → `ux-research`; committed behavior → `product-spec` |
| `codebase-explorer` | Explain how the relevant existing code works | Future design → `solution-architecture`; defects → `debugging` |
| `project-knowledge` | Maintain a concise, source-grounded project-specific reference | Project-local facts → owning specialist; one-time exploration → `codebase-explorer` |
| `product-readme` | Repository README presentation, onboarding, audit, and sync from project evidence | General docs stay direct; repository understanding → `codebase-explorer`; recurring internal facts → `project-knowledge` |
| `roadmap-status` | Present canonical project progress as a user-selected basic or detailed checkbox roadmap | Missing status → `project-knowledge`; new plan → `solution-architecture`; risk discovery → `project-audit` |
| `progressive-context-change-adoption` | Reconcile new evidence into canonical durable state for an active PCK project | Discovery → `project-audit`; material decision → `product-spec` / `solution-architecture`; execution stays in PCK |
| `project-state-change-adoption` | Reconcile new evidence into a non-PCK project's declared durable planning state | PCK → `progressive-context-change-adoption`; discovery → `project-audit`; material decision → `product-spec` / `solution-architecture` |
| `affine-notion-graph-sync` | Read-only Notion imports into self-hosted AFFiNE graphs | Markdown document sync → `notion-markdown-workspace-sync` |
| `notion-markdown-workspace-sync` | Human-invoked, conflict-aware Notion ↔ Markdown project document sync | Notion graph import → `affine-notion-graph-sync`; background recovery design → `reliability-review` |
| `solution-architecture` | Decide how a non-trivial change fits the existing system | Product scope → `product-spec`; visual direction → `frontend-design` |
| `feature-development` | Orchestrate a non-trivial feature across specialist skills | Does not replace specialist ownership |
| `frontend-design` | Visual concept/art direction | Existing-system consistency → `design-system`; supplied Figma → `figma-to-code` |
| `apply-aesthetic` | Reusable visual-direction decisions | Broad concept → `frontend-design`; system implementation → `design-tokens` / `design-code` |
| `brandkit` | New-product token and theme foundation | Platform artifacts → `token-build` |
| `design-tokens` | Token layers, themes, and compatibility | Generated outputs → `token-build`; components → `design-component` |
| `design-component` | Reusable component anatomy, states, and behavior contract | Framework code → `design-code` |
| `design-code` | Token-aware framework implementation | Fidelity/a11y/behavior checks → QA specialists |
| `design-qa` | UI evidence plan and consolidated coverage | Does not replace `visual-qa`, `accessibility-review`, or browser testing |
| `design-review` | Expert review of UI quality and trade-offs | Exact visual match → `visual-qa`; remediation → owning specialist |
| `figma-integration` | Figma/code parity contract | Figma-driven UI implementation → `figma-to-code` |
| `governance` | Design-system compatibility/deprecation | General project governance remains outside this skill |
| `image-to-code` | Safe reference-image reconstruction | Figma source → `figma-to-code`; visual comparison → `visual-qa` |
| `migrate-design-system` | Role-by-role UI-system mapping and rollout | Token/component/code changes → specialist owners |
| `prototype` | Prototype fidelity and learning plan | Production work → `feature-development` / `design-code` |
| `redesign` | Audit-first, behavior-preserving UI improvement | Product behavior changes → `product-spec` / `solution-architecture` |
| `token-build` | Deterministic token transformations | Source changes → `design-tokens`; release evidence → `release-check` |
| `ux-writing` | State-aware interface language | Product requirements → `product-spec`; semantic effects → `accessibility-review` |
| `design-system` | Reuse existing tokens/components/patterns | Does not invent art direction |
| `figma-to-code` | Translate supplied Figma/reference intent to production code | Post-implementation fidelity → `visual-qa` |
| `responsive-design` | Deliberate layout/content adaptation across viewport sizes | Art direction → `frontend-design`; rendered verification → `visual-qa` |
| `motion-design` | Purposeful transitions, motion, scroll behavior, micro-interactions | Base visual direction → `frontend-design`; runtime cost → `performance-review` |
| `apple-quality-interface-refinement` | Preservation-first craft, state, and coherence pass on an existing UI | Direction change → `redesign`; new art direction → `frontend-design`; final visual evidence → `visual-qa` |
| `debugging` | Find and fix root causes of incorrect behavior | Behavior-preserving cleanup → `refactor` |
| `refactor` | Improve internal structure while preserving behavior | Unknown defect → `debugging`; material redesign → `solution-architecture` |
| `testing` | Unit/integration/regression test strategy and implementation | Browser E2E → `playwright-testing` |
| `verification-harness` | Project-local real-surface verification harness and concise feature map lifecycle | Test implementation → `testing` / `playwright-testing`; final decision → `release-check`; product defect → `debugging` |
| `visual-qa` | Compare implemented UI to approved visual intent | Functional browser behavior → `playwright-testing` |
| `playwright-testing` | Browser-level functional/E2E verification | Visual fidelity → `visual-qa`; a11y → `accessibility-review` |
| `accessibility-review` | Accessibility-specific audit/remediation | Does not broadly redesign UI |
| `exploratory-qa-audit` | Discover and reproduce unknown user-observable functional defects in a runnable product | Root cause and fix → `debugging`; regression automation → `playwright-testing` / `testing`; comprehension → `ux-usability-audit` |
| `ux-usability-audit` | Human-centered usability and interaction logic of an exercised interface | Structural model → `information-architecture`; broad rework → `redesign`; accessibility criteria → `accessibility-review` |
| `performance-review` | Evidence-based performance diagnosis | Does not perform speculative architecture rewrites |
| `code-review` | Correctness/regression/maintainability review of a change | Deep security → `security-review` |
| `security-review` | Security/trust-boundary review | General quality → `code-review` |
| `quality-constraints` | Durable project-specific machine-checkable quality contract | Behavior tests → `testing`; ship decision → `release-check`; CI implementation alone is not a contract decision |
| `adversarial-decision-review` | One bounded fresh-context challenge of a non-trivial pre-implementation decision | Approach → `solution-architecture`; completed diff → `code-review`; no recursive reviewers |
| `source-driven-implementation` | Authoritative grounding for one version-sensitive implementation choice | Provider contract → `api-integration-review`; generic research and architecture are out of scope |
| `privacy-review` | Whether personal data should be collected, how far it travels, how long it is kept | Attack path → `security-review`; storage health → `data-storage-review` |
| `api-integration-review` | The consumed contract of an API the project does not control | Failure semantics → `reliability-review`; credentials → `security-review` |
| `release-check` | Final evidence-based ship/no-ship gate | Material defect → hand back to owning skill |
| `product-release-notes` | Editorial release narrative and user upgrade communication for a specific version | Overview → `product-readme`; readiness → `release-check`; migration design → `data-migration`; release engineering stays project-owned |
| `change-impact-analysis` | Map what a proposed change can affect before an approach is chosen | Approach → `solution-architecture`; persisted transition → `data-migration` |
| `data-storage-review` | Durable data health at rest and in normal read/write use | Format transition → `data-migration`; measured slowness → `performance-review` |
| `data-migration` | Transition between persisted schemas, formats, and versions | Storage health → `data-storage-review`; ship decision → `release-check` |
| `deprecation-lifecycle` | Retire non-persisted API/service/feature/module after consumer migration | Persisted transition → `data-migration`; consumer discovery → `change-impact-analysis` |
| `concurrency-review` | Concurrency, ordering, cancellation, reentrancy, shared-state correctness | Observed defect → `debugging`; recovery semantics → `reliability-review` |
| `reliability-review` | Failure, retry, idempotency, partial-state and recovery semantics | Reproducible failure → `debugging`; visibility → `observability-review` |
| `observability-review` | Whether production behavior and failures can be diagnosed | Reproducible defect → `debugging`; sensitive output → `security-review` |
| `project-audit` | Breadth-first technical health orchestration across a repository | Each deep dive → the specialist owner |
| `interdisciplinary-project-audit` | Cross-discipline blind spots across product, UX, business, operations, data, engineering | Technical depth → `project-audit`; committed direction → `product-spec` |
| `skill-authoring` | Procedure for adding, changing, or retiring a skill in this library | Existing-overlap detection → registry validator and routing evals |
| `credit-codex-contributor` | Repository attribution workflow | Unrelated to engineering workflow skills |

## Progressive references

Some skills carry scenario-specific protocols under `references/`. A reference is
part of its owner, never a competing skill, and is loaded only when the trigger
declared in `skills/registry.yaml` applies.

- `solution-architecture` owns `implementation-preflight` (plan safely before editing) and `solution-challenge` (only when several materially different approaches are genuinely viable).
- `feature-development` owns `execution-briefs-and-recovery` for an approved plan with genuinely independent tasks, bounded handoffs, or recovery after context loss, and `unattended-decision-trail` only when the task explicitly needs non-canonical long-run execution scratch.
- `code-review` owns `independent-implementation-review`, `recent-changes-review`, `dependency-introduction-review`, `architecture-fit-review`, `quick-check`, `minimality-overengineering-review`, `spec-quality-scoped-rereview`, and `multi-model-adversarial-review` only for an explicitly requested or project-required, authorized completed-diff review.
- `debugging` owns `root-cause-debugging`, `related-bug-hunt`, `duplicate-work-investigation`, `state-consistency-audit`, and `lifecycle-resource-cleanup-audit`.
- `testing` owns `regression-test-builder`, `test-gap-analysis`, and `edge-case-hardening`.
- `project-audit` owns `comparative-solution-audit`, loaded only when external analogous implementations would materially test a repository finding.
- `progressive-context-change-adoption` has no progressive reference: its incoming audit, specification, or plan remains project-owned cold evidence and is referenced from canonical PCK state rather than copied into the skill.
- `project-state-change-adoption` has no progressive reference: it reads only the project's already declared durable owners and retains incoming material at its existing source.
- `performance-review` owns `performance-degradation-investigation` and `startup-initialization-audit`.
- `refactor` owns `behavior-preserving-refactor`; `release-check` owns `release-regression-check` and `production-readiness`; `security-review` owns `web-surface-triage` and `security-trust-boundary-review`; `data-storage-review` owns `large-dataset-handling`.
- `product-spec` owns `success-metrics`, loaded only when the spec must also define how success is measured.
- `exploratory-qa-audit` owns `exploratory-charter` (risk-based session planning), `defect-evidence` (reproduction, severity, confidence, report fields), and `exploratory-test-heuristics` (the variation catalogue).
- `skill-authoring` owns `behavior-evaluation` when a proposed library rule claims to prevent a specific failure and needs baseline plus positive and negative evidence, and `post-run-learning` only for explicit recurring-failure promotion.
- `change-impact-analysis` owns `safety-proof` whenever the explicit impact-analysis concern is selected, so its mandatory primary-safety claim has one consistent proof ladder.
- `verification-harness` owns `harness-contract` for project-local real-surface launch, proof, isolation, cleanup, and feature-map semantics.

## Collision rules

### `product-spec` vs `solution-architecture`
`product-spec` owns what must be true for the user/product. `solution-architecture` owns how software should satisfy it. Architecture must not silently narrow or broaden product scope.

### `ux-research` vs `design-review` vs `product-spec`
`ux-research` plans or synthesizes evidence about user behavior. `design-review`
is expert evaluation when such evidence is unavailable or not required.
`product-spec` decides the committed product behavior after the relevant evidence
and trade-offs are understood; none of these skills may present assumptions as
user research.

### `information-architecture` vs `design-system` vs `solution-architecture`
`information-architecture` owns the user-facing structure: navigation, content
hierarchy, labels, routes, and critical flows. `design-system` implements that
structure with existing UI conventions. `solution-architecture` owns software
module boundaries and integrations, not the product's sitemap.

### `journey-mapping` vs `ux-research`
`journey-mapping` turns existing evidence and explicitly labelled assumptions
into a shared experience/service model. `ux-research` determines how missing
evidence should be obtained or synthesized. A map does not establish that a
research study happened.

### `codebase-explorer` vs `solution-architecture`
`codebase-explorer` answers “how is it built now?” `solution-architecture` answers “how should we change it?” Exploration reports facts and constraints rather than prematurely choosing the future design.

### `verification-harness` vs `testing` vs `playwright-testing` vs `release-check` vs `project-knowledge`

`verification-harness` owns the cold-readable project-local contract for
launching, driving, observing, isolating, cleaning up, and mapping a real
surface. `testing` owns durable unit/integration coverage, and
`playwright-testing` owns implementation of browser E2E checks; neither turns
their test suite into the project's general operating contract. `release-check`
aggregates actual evidence and makes the sole readiness decision, while
`project-knowledge` records broader recurring project facts. A broken product
goes to `debugging`, not a documentation rewrite.

### `adversarial-decision-review` vs multi-model `code-review`

`adversarial-decision-review` challenges one bounded decision before
implementation. The optional multi-model protocol belongs only to
post-implementation `code-review`, is explicit and authorization-gated, and
does not create a second general review owner or auto-apply fixes.

### `project-knowledge` vs `codebase-explorer`

`project-knowledge` creates or updates a durable, opt-in project reference only
when facts recur across tasks. `codebase-explorer` maps the smallest relevant
area for the current task and should not create persistent documentation merely
because it inspected files.

### `product-readme` vs direct documentation edits

Substantial README creation, rebuilding, auditing, or synchronization belongs
to `product-readme`. A typo, wording change, one-line link repair, badge
replacement, or other isolated README fix is direct documentation work.
Selecting a compact, evidence-backed badge row is part of substantial README
architecture; adding or replacing one existing badge is not.
Choosing an evidence-bearing visual and its text alternative is part of a
substantial README rebuild or audit; an isolated image-path repair stays direct.
Generic `task.documentation` alone does not select `product-readme`.
Translation alone also stays direct; a substantial localized README rebuild
belongs here only when its reader journey or information architecture changes.

### `product-readme` vs `codebase-explorer`

`codebase-explorer` explains how the repository works. `product-readme`
consumes the necessary repository understanding to produce or audit the README.
If the user only wants an explanation, do not create a README artifact.

### `product-readme` vs `project-knowledge`

`project-knowledge` owns durable internal references of recurring verified
facts. `product-readme` owns the human-facing repository entry point. The
README must not become an internal agent knowledge pack.

### `product-readme` vs `project-audit`

README-specific accuracy, usability, and information-architecture audits
belong to `product-readme`; broad technical or project-health audits belong
to `project-audit`.

### `product-readme` vs companion documentation

`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `SECURITY.md`, API and architecture
documentation, and docs sites retain their separate owners. The README may
link to them but does not absorb their content.

### `product-readme` vs product and artifact implementation

README presentation documents actual behavior. It does not implement landing
pages or application UI, remediate security defects, or package reusable
artifact templates. Refer implementation work to its owner rather than making
the product match desired README claims. Authentic screenshots are evidence;
generated concepts must not be presented as application captures. A local
preview is not evidence of GitHub rendering, release publication, or deployment.

### `product-release-notes` vs `product-readme`

`product-readme` explains the product and first-use path. `product-release-notes`
explains a specific version relative to its previous published baseline,
including upgrade actions and limits. Shared editorial techniques do not merge
these artifact owners. A release description request does not trigger README work.

### `product-release-notes` vs `release-check`

`release-check` owns final readiness verification and the ship/no-ship verdict.
`product-release-notes` summarizes attributable release evidence without rerunning
product tests or implying readiness. Select both only when both editorial notes
and readiness verification are requested; the word release alone selects neither.

### `product-release-notes` vs `data-migration` and product implementation

Release notes communicate established upgrade and compatibility contracts.
Designing or executing a persisted transition remains with `data-migration`;
fixing product defects remains with `debugging` or the implementation owner.
Do not make product changes to justify desired announcement claims.

### `product-release-notes` vs direct documentation and release engineering

Routine chronological changelog upkeep, isolated typo/link fixes, and translation
alone stay direct. Substantial version-specific editorial narratives belong to
`product-release-notes`. Building/signing packages, publishing releases, changing
assets, and moving tags belong to the declared release process. Notes preparation
grants no publication authority. An explicitly authorized published-text edit
must preserve metadata/assets and be verified by fetching the result.

### `roadmap-status` vs `project-knowledge` vs `solution-architecture` vs `project-audit`

`roadmap-status` renders already-established project state in a user-selected
basic or detailed checkbox format; without a stated depth, it uses a runtime-native
choice UI when available and a checklist fallback otherwise before reporting. Detailed mode may enumerate referenced ADR decisions, canonical
unfinished tasks, acceptance gates, and queued phases, but it neither creates a durable fact pack nor decides a
future implementation sequence. `project-knowledge` resolves recurring or
conflicting project facts, `solution-architecture` decides a new technical plan,
and `project-audit` discovers risks and creates priorities from repository
evidence.

### `progressive-context-change-adoption` vs PCK adoption, audits, planning, and status

`progressive-context-change-adoption` is a user-invoked bridge for an already
active Progressive Context Kit project: it classifies incoming audit/spec/plan
evidence and writes only accepted, owned changes into durable PCK state. PCK's
local `existing-project-adoption` reconstructs initial state and must not be
re-run as a change-reconciliation shortcut. `project-audit` and specialist
audits discover findings; this skill does not rediscover or treat them as
requirements. `product-spec` and `solution-architecture` decide material scope
or technical forks; this skill records an approved outcome but never chooses
one silently. `roadmap-status` only presents established state. PCK execution
implements the active Phase after this bridge stops; completed phases remain
historical evidence and are extended rather than rewritten.

### `project-state-change-adoption` vs PCK, audits, planning, and status

`project-state-change-adoption` applies the same evidence-disposition discipline
only where a non-PCK project has already declared durable planning owners. It
must not infer an owner from a filename or create a new framework to finish the
task. PCK projects use `progressive-context-change-adoption`, which additionally
enforces PCK's Brief/Architecture/Roadmap/Phase/Completion Record semantics.
`project-audit` and specialist audits discover findings; this skill adopts
evidence after discovery. `product-spec` and `solution-architecture` decide
material direction; this skill records only an approved outcome.
`project-knowledge` is a factual pack, not current work state, and
`roadmap-status` presents established state without changing it. Neither
adoption skill implements the accepted work.

### `notion-markdown-workspace-sync` vs `affine-notion-graph-sync` vs `reliability-review`

`notion-markdown-workspace-sync` owns a user-invoked, point-in-time exchange
between Notion pages and editable Markdown project documents, including detecting
two-sided edits before either side is overwritten. `affine-notion-graph-sync`
owns read-only conversion of Notion content into an AFFiNE graph or canvas, not
document synchronization. `reliability-review` owns retry, failure, recovery,
and idempotency design when a request expands into a background or real-time
integration. This skill must not imply that a one-time sync is a live service.

### `feature-development` vs specialist skills
`feature-development` is an orchestrator. It selects justified specialists and preserves their boundaries; it should not mechanically run every skill or override specialist rules.

### Execution and review references vs existing owners
`feature-development` owns ephemeral execution briefs, safe batching, and recovery
of an already approved plan; durable project facts stay with their declared
owners, and no worktree, subagent, commit, or parallelism is mandatory.
`code-review` owns acceptance-criterion traceability and engineering-quality
review of a completed diff; `product-spec` owns unclear requirements, while
`release-check` retains the final evidence decision. `skill-authoring` evaluates
whether a library behavior claim is supported; it does not replace behavioral
testing or claim a model benchmark.

### `quality-constraints` vs `testing` vs `release-check` vs CI
`quality-constraints` decides and records the durable project-specific bar,
including its baseline, ratchets, exceptions, and anti-weakening rule.
`testing` implements behavior coverage; it does not set cross-cutting thresholds
by itself. `release-check` evaluates observed evidence against the existing bar;
it does not rewrite the bar at release time. CI implements enforcement of the
declared contract, but a workflow-file edit without a quality-policy decision is
ordinary project implementation rather than this skill.

### `adversarial-decision-review` vs `solution-architecture` vs `code-review`
`solution-architecture` chooses the approach. `adversarial-decision-review`
then gives a bounded artifact and contract one independent attempt at disproof
before implementation; it neither designs alternatives nor recursively spawns
reviewers. `code-review` judges an implemented diff after the fact. A focused
test or authoritative proof can make the adversarial review unnecessary.

### `source-driven-implementation` vs `api-integration-review` vs `project-knowledge`
`source-driven-implementation` verifies a narrow, version-sensitive pattern
against current primary sources after inspecting the project’s compatibility
requirements. `api-integration-review` owns the contract with a provider the
project consumes, including auth, pagination, and quota. `project-knowledge`
retains recurring verified project facts after the decision; it does not replace
the decision-time source check.

### Minimality guidance vs `solution-architecture` vs `feature-development` vs `code-review` vs `refactor`
Project instructions provide the compact default for direct work. `solution-architecture` owns the ordered pre-implementation decision when a non-trivial design is needed; it may not silently remove accepted product scope. `feature-development` rechecks that approved path when implementation begins, without duplicating architecture design. `code-review` judges only a completed diff for evidence-backed unnecessary complexity when requested, while `refactor` owns behavior-preserving cleanup. None of these treats validation, trust boundaries, error/recovery handling, security, accessibility, compatibility, reliability, or data protection as removable complexity.

### `frontend-design` vs `design-system`
`frontend-design` may propose an aesthetic direction when the brief leaves room for one. `design-system` ensures implementation reuses the existing system. If an explicit new design direction intentionally changes the system, the task/user decision wins; do not silently force old tokens back in.

### `frontend-design` vs `apply-aesthetic` vs `design-system`
`frontend-design` establishes a broad visual concept. `apply-aesthetic` turns an approved direction into reusable token and layout implications. `design-system` keeps implementation consistent with the current system. A supplied brand, Figma file, or approved reference remains higher precedence than all three.

### `design-tokens` vs `token-build` vs `design-component`
`design-tokens` owns source-layer roles and compatibility. `token-build` owns deterministic target generation. `design-component` owns how a reusable component consumes tokens. None may quietly redefine another layer.

### `design-component` vs `design-code`
`design-component` describes reusable anatomy, variants, states, and accessible behavior. `design-code` implements that contract in the repository's framework. Rendered correctness belongs to `visual-qa`, `accessibility-review`, and browser testing.

### `design-review` vs `design-qa` vs specialist QA
`design-review` is expert judgment. `design-qa` scopes and consolidates evidence. `visual-qa`, `accessibility-review`, and `playwright-testing` own their individual findings. Expert review is not a substitute for executed checks.

### `figma-integration` vs `figma-to-code` vs `image-to-code`
`figma-integration` owns token/component parity across Figma and code. `figma-to-code` implements from an approved Figma source. `image-to-code` reconstructs an image reference and must substitute protected identity assets. Neither implies that an image proves interaction or accessibility behavior.

### `redesign` vs product work
`redesign` improves an existing UI while preserving approved behavior. Changes to product scope, routes, data behavior, or user promises belong to `product-spec` and `solution-architecture` first.

### `frontend-design` vs `figma-to-code`
When Figma or an approved reference is supplied as the source of truth, `figma-to-code` should reproduce it instead of allowing `frontend-design` to reinterpret it. Use `frontend-design` only for unresolved visual choices.

### `responsive-design` vs `visual-qa`
`responsive-design` defines how layout/content should adapt. `visual-qa` checks the rendered result. QA should report discrepancies, not invent a different responsive system.

### `motion-design` vs `performance-review`
`motion-design` owns interaction intent and timing. `performance-review` may identify measured runtime cost and request optimization, but should not remove signature motion solely from preference.

### `apple-quality-interface-refinement` vs `redesign` vs `frontend-design`
All three improve an interface, and they differ by how much license they have
over the existing direction. `apple-quality-interface-refinement` keeps the
current visual language and raises execution quality inside it: hierarchy,
spacing and type coherence, component states, surface craft, purposeful motion,
and a before/after render loop. `redesign` is the owner when the direction
itself may change, and `frontend-design` is the owner when a new visual concept
must be invented. Apple's HIG is used by the refinement pass as a quality
benchmark only; importing Apple controls, materials, or token values to look
like Apple is out of scope for all three. Final visual evidence stays with
`visual-qa`, deep usability diagnosis with `ux-usability-audit`, and
accessibility criteria with `accessibility-review`.

### `debugging` vs `refactor`
`debugging` changes code to correct a known defect after evidence-based diagnosis. `refactor` preserves behavior while improving structure. Do not disguise a behavior change as a refactor.

### `testing` vs `playwright-testing`
`testing` owns unit/integration/regression coverage. `playwright-testing` owns browser E2E flows. Choose the cheapest reliable layer; do not duplicate the same behavior at every layer without reason.

### `visual-qa` vs `playwright-testing`
`visual-qa` answers “does it look right?” `playwright-testing` answers “does it work in a browser?” A single browser session may gather evidence for both, but findings remain classified by owner.

### `exploratory-qa-audit` vs `debugging` vs `playwright-testing` vs `testing`
Ownership follows what is already known about the defect. Nobody has observed a
specific defect yet and the product must be exercised to find one →
`exploratory-qa-audit`; it stops at a reproduction, evidence, severity, and
confidence. A defect has been observed and the cause is unknown → `debugging`,
which owns diagnosis and the fix. A flow is already known and must be verified
deterministically or protected against regression in a browser →
`playwright-testing`; outside the browser → `testing`. Exploration must not
silently become repair, and a defect discovered during exploration is not
diagnosed inside this skill.

### `exploratory-qa-audit` vs `ux-usability-audit` vs `visual-qa` vs `project-audit`
`exploratory-qa-audit` asks whether the product works correctly;
`ux-usability-audit` asks whether it is understandable and usable;
`visual-qa` asks whether it looks the way it was approved to look. A behavior
that is technically correct but confusing is a usability finding, not a defect,
and visual polish is never a functional severity. `project-audit` reviews the
repository's technical health from source; it does not replace exercising a
running product, and this skill does not replace a source-level audit.

### `ux-usability-audit` vs `design-review` vs `redesign` vs `information-architecture`
`ux-usability-audit` audits a product that was actually exercised and reports
task-level usability evidence: comprehension, discoverability, states, recovery,
efficiency, and microcopy. `design-review` is expert critique of UI quality and
trade-offs, including a design artifact that cannot be exercised.
`redesign` executes a broad, behavior-preserving UI improvement once the
direction is agreed; a usability audit implements only local, high-confidence
interaction fixes and hands larger rework over. `information-architecture` owns
deciding navigation, hierarchy, and route semantics; the audit reports observed
structural problems rather than redefining the sitemap. None of them may present
expert observation as user research; that remains `ux-research`.

### `code-review` vs `security-review`
`code-review` can flag an obvious security problem, but security-sensitive surfaces should be handed to `security-review` for threat-focused analysis. `security-review` should not fill its report with general formatting or maintainability opinions.

### `release-check` vs every other skill
`release-check` does not redo all prior work. It verifies evidence and delegates material failures back to the relevant owner. It should never claim that an unavailable check passed.

### `debugging` vs `concurrency-review` vs `reliability-review` vs `observability-review`
An observed defect starts in `debugging`. Hand off only when evidence shows the
primary mechanism belongs to a specialist: plausible interleaving of concurrent
actors → `concurrency-review`; retry, idempotency, partial-state, or recovery
semantics → `reliability-review`; the failure cannot be understood from available
production signals → `observability-review`. A proactive review of one of those
concerns may start directly in the specialist without an observed defect.

### `data-storage-review` vs `data-migration` vs `performance-review`
`data-storage-review` owns durable data in normal operation: source of truth,
integrity, growth, retention, cleanup, and recovery. `data-migration` owns the
transition between persisted schemas, formats, or versions, including legacy
records, mixed versions, interruption, and rollback. `performance-review` owns a
measured performance symptom even when data volume contributes. None of them may
silently delete durable user data to improve a metric.

### `deprecation-lifecycle` vs `data-migration` vs `change-impact-analysis`
`deprecation-lifecycle` owns retiring a non-persisted API, service, feature, or
module after a replacement is proven and consumers migrate. `change-impact-analysis`
maps unknown consumers before that lifecycle is designed. `data-migration` owns
persisted schema/format/identifier compatibility, including legacy records and
mixed versions; the lifecycle skill must hand those transitions over rather than
merge the two responsibilities.

### `change-impact-analysis` vs `solution-architecture` vs `code-review`
`change-impact-analysis` answers "what could this break?" before an approach is
chosen; it does not design or implement. `solution-architecture` chooses the
approach. `code-review` judges an already implemented change, including its
architecture fit. Blast-radius findings must distinguish confirmed dependencies
from plausible but unverified risk.

### `project-audit` vs `interdisciplinary-project-audit` vs specialist reviews
`project-audit` is a breadth-first technical orchestrator; it discovers where a
specialist review is justified rather than performing every discipline at full
depth. `interdisciplinary-project-audit` covers cross-discipline blind spots
including product, UX, business, operations, and support. Both are `ASK`-tier:
they require an explicit user request, and neither may implement broad changes
during discovery.

The `project-audit` comparative-solution protocol tests a technical finding
against relevant external implementations after the repository baseline is
known. It does not own product discovery, substitute a specialist review, or
make a competitor feature an implied requirement.

### `privacy-review` vs `security-review` vs `data-storage-review` vs `observability-review`
`security-review` asks whether an attacker can reach the data.
`privacy-review` asks whether the data should exist, how far it travels, and how
long it is kept, including telemetry and third-party analytics.
`data-storage-review` owns the durability, growth, integrity, and recovery of
data that has already been justified. `observability-review` may request a
diagnostic signal, but the personal content of that signal is decided here.
Encryption and access control never substitute for minimization, and none of
these skills issues a legal conclusion.

### `api-integration-review` vs `reliability-review` vs `security-review` vs `change-impact-analysis`
`api-integration-review` owns the contract with a provider the project does not
control: response shape, auth model and expiry, versioning and deprecation,
pagination and completeness, documented rate limits, and environment
separation. `reliability-review` owns what the system does when that call fails,
times out, is throttled, or runs twice. `security-review` owns credential
storage, scope, SSRF, and handling of untrusted responses.
`change-impact-analysis` owns finding consumers of a contract the project itself
is changing. The provider's current documentation outranks both the code's
assumptions and recalled API knowledge.

### `skill-authoring` vs the validators vs `documentation`
`skill-authoring` decides whether a proposed capability becomes a skill, a
reference inside an existing owner, registry metadata, or nothing, and then
carries out the full change set. Detecting problems in the library that already
exists is not its job: duplicate ownership, unresolved handoffs, dead trigger
vocabulary, colliding trigger expressions, and skills no scenario exercises are
enforced deterministically by `scripts/validate_registry.py` and
`scripts/evaluate_scenarios.py` through `scripts/gate.py`. Durable policy about
how the library evolves stays in `docs/workflow-maintenance.md` rather than
inside a skill. `skill-authoring` is `user`-invocation only so it cannot be
selected inside a repository that merely consumes the library.

### Experimental skills
Skills marked `experimental` in `skills/registry.yaml` are routed at `PROPOSE` or
`ASK` so their selection is announced or requested rather than silent. Promotion
to `active` requires real-world use; status is not evidence of quality.

## External skills/plugins

This repository intentionally avoids duplicating provider-specific capabilities when an official external skill/plugin already owns them well. Provider tools such as Figma MCP/plugins can be used by `figma-to-code` and `figma-integration`; their configuration and credentials remain outside the portable skill library.
