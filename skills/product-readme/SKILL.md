---
name: product-readme
description: Create, substantially improve, audit, or synchronize a repository README as a polished product entry point, with a clear use case, practical quick start, verified capabilities, useful visuals, and links to deeper documentation. Use for README creation, editorial restructuring, or requests for a professional open-source presentation; not routine typo/link edits, general documentation, landing-page implementation, or README translation alone.
---

# Product README

Make a new visitor understand the product, decide whether it fits, and reach a first useful result. Treat requests such as “a README like a major open-source project” as an editorial quality target, never a claim of popularity or maturity.

## Owns

Repository README presentation, onboarding, auditing, and synchronization grounded in current project evidence. Adapt to applications, CLIs, libraries, services, developer tools, monorepos, templates, and knowledge repositories; a first useful result need not be executable.

## Use when

- A repository needs a new root README or substantial editorial restructuring.
- A README should become a professional product entry point with a clear audience and first-use path.
- The user requests a README-specific audit or synchronization with the current repository.

## Do not use when

- The request is an isolated typo, wording, badge, link, or image-path fix, or translation alone; use direct documentation work.
- The target is agent instructions, contribution/security guides, API/reference documentation, a docs site, or a landing page.
- The user only wants repository understanding; use `codebase-explorer`.
- The request is a broad technical-health audit; use `project-audit`.
- The task is to record recurring internal facts; use `project-knowledge`.
- Product behavior must change to justify a README claim, or a reusable artifact-template package is requested.

## Workflow

### Choose the narrowest mode

Infer the mode without asking when the request is clear:

- **CREATE:** no adequate README exists; create one from repository evidence.
- **REBUILD:** substantially improve structure and presentation while preserving verified meaning and intentional identity.
- **SYNC:** update only claims and routes affected by current project changes.
- **AUDIT:** report factual and editorial findings without editing unless requested.

### Establish the facts

Read repository instructions and the current README before editing. Inspect the smallest relevant evidence set: product purpose, manifests/version, actual entry points, supported platforms, install/build commands, release artifacts, license, documentation and screenshot inventory. Preserve unrelated edits and follow the repository's planning/handoff rules.

Apply explicit user instructions, project policy, authoritative project artifacts, and existing conventions before this skill's generic guidance. Preserve accurate project identity, attribution, intentional visuals, and localization structure. Inspect package-level READMEs when a monorepo's root must route readers to them.

Identify the audience and product type from evidence: end-user application, CLI, library, service, or developer tool. Keep the existing documentation language unless the user asks to change it. Ask only when a missing fact materially changes the audience, positioning or scope.

Separate implemented behavior, published downloads, current source, proposed features and verified acceptance. A successful build does not establish hardware/platform support. Verify time-sensitive compatibility or provider claims against current primary sources when needed. Do not infer release publication from a local version number or prepared release notes.

Keep an internal evidence map: verified facts, inferences, and unknowns. Publish factual claims only from verified evidence; surface unresolved facts only when they materially limit the result.

### Build the reader's path

Lead with what the product helps someone do and a recognizable situation where it is useful. Replace implementation history and vague superlatives with concrete actions and outcomes supported by the repository.

Choose the structure around the product; this is a useful default, not a mandatory template:

1. Identity, one-sentence purpose and a prominent primary action.
2. A representative screenshot, output sample or minimal usage example.
3. Reasons to use it, tied to real tasks.
4. Installation or download choice and requirements.
5. A short path to the first useful result.
6. A skimmable capability summary and additional visuals where useful.
7. Material status/compatibility limits and a documentation map.
8. Build/contribution paths, security reporting, license and attribution.

For a desktop app, lead to downloads and a UI workflow. For a CLI, show installation and a realistic command with expected output. For a library, show installation and a minimal working integration. For a service, explain prerequisites and how to start and verify it. Do not force GUI screenshots, installer tables, runtime claims or a fixed section count onto other product types.

For a monorepo, orient readers at the root and link to package-level sources. For a knowledge repository or template, make the first useful navigation or adoption step clear. Include architecture, a semantic repository map, FAQ, or roadmap only when the audience needs them and maintained sources support them.

Explain genuine choices with compact tables: packages, modes, scopes or capabilities. Write quick-start steps in the order a new user must perform them, including non-obvious prerequisites and how they know the operation succeeded. Use actual control names and valid commands; never fill missing product behavior with invented examples.

Check the first visit before adding detail: can a newcomer identify the project and audience, judge whether it fits, and find a legitimate first useful action without guessing commands or prerequisites? Repair the reader's path when any answer is no.

### Control information density

The README should support evaluation and first use. Move substantial operational detail into a linked guide when it obscures that path: configuration semantics, storage/backups, recovery, troubleshooting, detailed verification or long galleries. Reuse an existing guide when it already owns the information. Do not create a documentation hierarchy for a small project that fits on one page.

When moving information, preserve its meaning and update links. Keep decision-critical limits visible beside the relevant promise or action: unsupported OS, destructive effects, incomplete recovery, preview status, credentials policy or experimental functionality. Link to exact details rather than repeating the internal audit vocabulary throughout the page. A terse warning must not imply a guarantee that the detailed text denies.

Use plain language, short paragraphs and purposeful headings. Remove repeated feature descriptions, chronological implementation notes, generic slogans, decorative sections and requests for stars. Never describe the repository as popular, production-ready, secure, fully tested or broadly supported without evidence.

### Use visuals as evidence

Prefer repository-owned logos and authentic current screenshots or captured output. Inspect every selected image for readability, version relevance and private data. Use synthetic fixture data where possible. Do not expose real addresses, account names, private projects, credentials or tokens in public assets.

Place a strong overview near the introduction when it helps explain the product. Keep secondary images in a compact clickable gallery; use expandable sections for depth. Add meaningful alt text and captions where the workflow is not self-evident. Ensure the full-size image remains reachable.

When motion demonstrates the outcome better, use an authorized short recording or GIF with a text alternative; otherwise prefer ordered screenshots or a minimal output sample.

Distinguish runtime screenshots, isolated component captures and illustrative concepts. Label older captures when they predate material changes; do not claim freshness from the file date alone. Generated artwork may explain an idea but must never masquerade as application evidence. Obtain new captures only through an authorized safe path; do not start live network actions, change OS settings or upload private sources merely to decorate a README.

Use only useful, truthful badges with valid targets, such as CI status, platform, license or preview status. Avoid manufactured metrics and badge walls. Keep essential information as text so remote badges are not the only source of a requirement or status.

### Verify the result

- Cross-check each material capability, command, package name, path, version and support statement against its source. Preserve attribution and do not turn plans into shipped features.
- Check Markdown and HTML links, local images, relative paths, fragments and navigation anchors. Confirm the target repository's renderer handles tables, nested image links and expandable sections.
- When tools permit, render locally and inspect a wide and narrow view: first-screen hierarchy, legible images, wrapping, gallery expansion, broken assets and page overflow. A local preview is not proof of actual GitHub rendering or publication. Report renderer limits honestly.
- Run the repository's required documentation checks and appropriate formatting/link gates. Do not rebuild an application or run live integration tests solely because prose changed, unless repository policy requires them or a command's correctness needs verification.
- Review the diff for information accidentally dropped, duplicated guides, stale cross-links and unrelated changes. Fix only defects within the authorized documentation scope.

For multilingual README sets, preserve translation links and the source-language convention. Update other variants only when requested or required by project policy; otherwise report material translation drift.

In AUDIT mode, evaluate the existing README against the same checks, separate factual defects from editorial improvements, and propose a project-fit structure without silently rewriting it.

### Identify synchronization triggers

Revisit affected README claims when identity, audience, distribution, platform support, commands, public API, configuration, license, contribution paths, documentation topology, or visual evidence changes. Synchronize only affected content; unrelated repository changes do not justify a full rewrite.

## Rules

- One evidence-backed reader journey determines the structure; no universal section order or mandatory visual applies.
- Preserve useful project-specific meaning and keep substantial detail with its canonical documentation owner.
- Keep material limitations beside the relevant claim or action, even when detailed instructions move elsewhere.
- Do not invent capabilities, package names, commands, release publication, support guarantees, or social proof.
- Distinguish commands checked against sources from commands actually executed, and local rendering from publication.
- Stay within authorized documentation work. README work does not authorize product changes, live network actions, OS changes, uploads of private material, releases, or repository-setting changes.

## Handoffs

- Repository behavior cannot be understood efficiently → `codebase-explorer`.
- Recurring internal project facts need a durable reference → `project-knowledge`.
- Findings require broad technical-health investigation → `project-audit`.
- Version-specific release narrative and user upgrade communication → `product-release-notes`.
- Product implementation, security remediation, UI design, or artifact-template packaging → the owning workflow; do not absorb it into README work.
- Another documentation artifact is the primary deliverable → direct documentation work or that artifact's owner.

## Output contract

Provide the finished README and any necessary linked guide/assets in the intended repository. Report the main editorial changes, files and observed checks; mention only material remaining uncertainty. Follow the user's current commit/push instructions and repository gates. Creating a README does not authorize publishing a release, changing repository settings or uploading private material.

For AUDIT, return findings with evidence, the proposed section architecture, and unresolved facts to verify before rewriting; leave files unchanged unless editing was requested. Never claim execution, rendering, publication, or improved agent behavior from source inspection alone.

This skill owns repository presentation and onboarding prose. General API/reference documentation, application UI design, product implementation, security remediation and reusable artifact-template packaging remain outside its scope.
