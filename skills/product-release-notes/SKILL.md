---
name: product-release-notes
description: Create or substantially improve release notes for a specific software version, translating verified shipped changes into user benefits, practical upgrade guidance, compatibility changes and known limitations. Use for release announcements, GitHub release descriptions and editorial rewrites; not product READMEs, routine changelog maintenance, release engineering or unsupported marketing claims.
---

# Product Release Notes

Help a reader decide whether to install this version, understand what changes for them, and update successfully. Requests for notes “like a major open-source project” describe editorial quality, not popularity, maturity or permission to invent claims.

## Owns

The editorial release narrative and user upgrade communication for a specific software version, grounded in its exact source and publication evidence.

## Use when

- A specific version needs release notes, a release announcement, or a GitHub release description.
- Existing release notes need a substantial editorial rewrite to explain user benefits, upgrade actions, compatibility, and limitations.

## Do not use when

- The task is product overview or onboarding; use `product-readme`.
- The user asks for final ship/no-ship verification; use `release-check`.
- The request is routine chronological changelog maintenance, an isolated typo/link fix, or translation alone; use direct documentation work.
- A migration must be designed or executed; use `data-migration`.
- The task is to fix product bugs, build/sign packages, execute a release pipeline, or invent marketing claims.

## Workflow

### Establish the release boundary

Read repository instructions, existing notes and the relevant changelog. Inspect Git status and preserve unrelated work. Determine the target version, release channel, exact source and previous published version from evidence. A version in a manifest or a prepared notes file does not establish publication. Local-only candidates and skipped versions are not automatically the comparison baseline.

For an existing published release, inspect its actual title, body, prerelease state, tag target and asset metadata. For an unpublished release, identify the intended source and label publication/verification as pending. Use the smallest relevant combination of source diff, commits, accepted requirements, tests and release evidence; do not dump the entire history into context or prose.

Keep these distinct:

- A change present in the released source versus a newer change on the default branch.
- A product behavior fix versus a test, CI, documentation or packaging correction.
- Planned work versus shipped capabilities.
- Observed verification versus support guarantees or pending native acceptance.

If a material claim cannot be verified, omit it or state its uncertainty. Ask about the target release or audience only if the repository and session do not resolve it. Preserve the user's documentation language and intended readership.

Use repository and shell evidence first. A GitHub connector or authenticated CLI can supply publication metadata when available. If remote state cannot be read, continue a local draft from verified source, mark publication/assets as unverified, and do not overwrite a published release. If browser rendering is unavailable, perform source/link checks and report that limitation.

### Write the reader's story

Open with the defining improvement and why it matters in a recognizable task. Use concrete before/after behavior when it helps: what users can now do, what no longer fails, or what they must change during an upgrade. Avoid generic celebration, internal task IDs, commit chronology and implementation jargon in the main narrative.

Select the structure proportionate to the release. A useful shape is:

- A concise introduction and a few major highlights with user outcomes.
- Other meaningful improvements/fixes, grouped for scanning.
- Download or installation guidance when relevant to the product.
- Upgrade steps, breaking changes and data/configuration compatibility.
- Known issues and material limits.
- Brief, attributed verification plus changelog/compare/support links.

A small patch may need only a paragraph and a few bullets. A library release may need an API migration example rather than download buttons; a service may need rollout or operator guidance. Do not add empty sections, force a fixed number of highlights, or repeat the same feature in every section.

Translate mechanics into consequences without overstating them. Explain a fix's trigger and resulting behavior. State breaking changes and required user action prominently, not inside a collapsed appendix. Keep all critical data-loss, security, recovery and platform restrictions visible near the affected promise or update action.

### Make installation and upgrades actionable

Link actual assets for the exact version when available. Compare package names against published metadata; do not guess asset URLs or label a portable package fully self-contained without evidence. For unpublished packages, make intended filenames and missing availability clear. Explain meaningful format choices and retain runtime/architecture/signing requirements.

Include only update steps supported by the product: backups, shutdown requirements, file replacement, migration or configuration edits. Distinguish preserved data, new preference files, schema changes and irreversible migrations. Do not promise automatic rollback, complete recovery or downgrade compatibility unless verified. Link detailed contracts or an existing guide rather than duplicating long technical manuals.

For version-sensitive OS/runtime/provider claims, check current primary documentation when needed and cite it. Bundled dependencies do not extend platform support. Do not remove preview/experimental status or acceptance limits to make the announcement sound confident.

### Keep evidence concise and accurate

Use a short verification statement only when the evidence is useful to readers. Attribute numbers/results to the exact release source and environment. A passing build/unit suite, component render, hosted install test and physical-device check establish different things. Never imply an editorial rewrite reran product tests.

Put lengthy CI failure history, test fixture details, internal decision records and unresolved research in the existing technical evidence documents. Preserve meaningful known issues in the notes themselves, with plain-language impact and workarounds where known. Do not call a test-only correction a production bug fix, or treat a later green run as proof that an unresolved issue is closed.

Preserve license, attribution and required notices. Credit only actual contributors/evidence; never invent adoption, benchmark, security, compatibility or production-readiness claims. Inspect screenshots or output for relevance and private data if visuals materially explain a release; decoration alone is not a reason to generate assets.

### Validate and publish within scope

Check version/channel/baseline, assets, fragment anchors, external destinations and any version-pinned repository links. Notes must work both in their repository file and on the release page; relative repository paths can resolve incorrectly in release bodies. Prefer exact version links for version-specific source/contracts and a suitable maintained guide for operational help.

Run required repository documentation checks. Where practical, render and inspect the notes at wide and narrow widths for hierarchy, tables, wrapping and navigation. A local preview is not proof of actual hosting. Review the diff for dropped restrictions, stale claims, duplication and accidental changes to older releases.

Writing notes does not itself authorize Git pushes, release publication, tag movement or asset changes. Follow the user's explicit publication scope and repository gates. If updating the text of a published release is authorized:

1. Preserve the pre-edit body and relevant metadata locally.
2. Update only the requested text/title using a structured field or notes file; never rebuild, reupload assets or move tags as a side effect of editing prose.
3. Fetch the result and compare its body with the intended file. Confirm unchanged channel, tag/source and asset identities/hashes/sizes unless changes to those were separately authorized.
4. If a check fails, inspect the discrepancy before another mutation. Stop publication on unresolved target/source/asset identity changes; never repair them by force or claim success.

Keep the repository's canonical notes synchronized with the published text when both are in scope. Report the release/file link, concrete editorial changes, observed checks and commit/publication outcome; mention only material remaining uncertainty. Do not claim publication from a prepared file or successful local commit alone.

## Rules

- Keep exact version, channel, source, and previous published baseline distinct from local candidates and the current default branch.
- Explain verified user outcomes and update actions; retain material restrictions beside the affected claim.
- Attribute verification to the release source and environment; preparing prose does not rerun product tests or establish support guarantees.
- Preserve unrelated edits, prior releases, notices, contributor attribution, and canonical documentation ownership.
- Writing notes does not authorize pushes, release publication, tag movement, asset changes, or product implementation. Explicit authorization and project gates govern any external write.

## Failure modes / anti-rationalization

- **"The manifest version proves it shipped."** Check publication metadata; otherwise describe an unpublished candidate.
- **"The fix is on main, so it belongs in these notes."** Verify that the change exists in the exact release source before including it.
- **"Editing release text can refresh its assets too."** Change only authorized text/title; preserve tag/source, channel, and assets, then fetch and compare.
- **"A green test rerun closes the user issue."** A test-only correction or different environment does not establish that the product defect is fixed.

## Handoffs

- Product overview and first-use onboarding → `product-readme`.
- Final release readiness or missing product verification → `release-check` when that verification is requested; do not run its full gate merely to rewrite notes.
- Missing migration design, compatibility contract, or downgrade evidence → `data-migration`; describe uncertainty rather than inventing an upgrade path.
- Product defects, packaging, signing, or deployment work → the project's owning implementation or release process.

## Output contract

Return the notes file or authorized release URL, target version/channel, exact source and comparison baseline, main editorial changes, upgrade/compatibility limits, observed checks, and commit/publication outcome. Identify material unavailable evidence. Distinguish source-verified commands from executed checks, and a prepared local file from a published release.

When published text is updated within scope, retain the local pre-edit snapshot, report the fetched text comparison and unchanged tag/source/channel/assets, and synchronize canonical repository notes when also authorized. Do not claim improved model behavior from routing tests alone.

## Scope

Own the editorial release narrative and user upgrade communication. Product overview/onboarding belongs to README work; maintaining a chronological changelog, designing migrations, fixing product bugs, building/signing packages and executing a release pipeline are separate responsibilities. Adapt to existing release processes rather than introducing another one.
