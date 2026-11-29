#!/usr/bin/env python3
"""Cross-platform project runtime for Agents DevKits."""

from __future__ import annotations

import argparse
import fnmatch
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))

from project_manifest import ManifestError, load_yaml_subset  # noqa: E402
from platform import (  # noqa: E402
    REQUIREMENT_KEYS,
    load_capability_registry,
    resolve_route,
    validate_project_manifest,
    validate_skill_registry,
    version_is_compatible,
)

PCK_AGENT_SENTINEL = "\n\n<!-- PROJECT-SPECIFIC-INSTRUCTIONS -->\n\n"
PCK_VERSION_REQUIREMENT = ">=1.6 <3.0"
INTEGRATION_PROVIDERS = {
    "standard": "agents-devkits",
    "progressive": "progressive-context-kit",
}


def paths() -> tuple[dict, dict]:
    capabilities = load_capability_registry(ROOT / "capabilities/registry.yaml")
    registry = validate_skill_registry(
        ROOT / "skills/registry.yaml", ROOT, ROOT / "capabilities/registry.yaml"
    )
    return registry, capabilities


def project_path(raw_path: str) -> Path:
    value = Path(raw_path).resolve()
    if not value.is_dir():
        raise ManifestError("Project path does not exist. Create it first or pass an existing --path.")
    return value


def adapter_for(agent: str) -> tuple[Path, str]:
    if agent == "codex":
        return ROOT / "adapters/codex/AGENTS.template.md", "AGENTS.md"
    return ROOT / "adapters/claude/CLAUDE.template.md", "CLAUDE.md"


def detect_project_mode(target: Path) -> str:
    """Identify the PCK project runtime without inspecting its project memory."""

    return "progressive" if (target / ".progressive/VERSION").is_file() else "standard"


def resolve_project_mode(target: Path, requested: str, raw_manifest: dict | None = None) -> str:
    if requested != "auto":
        return requested
    integration = raw_manifest.get("integration") if isinstance(raw_manifest, dict) else None
    if isinstance(integration, dict) and integration.get("mode") in INTEGRATION_PROVIDERS:
        return integration["mode"]
    return detect_project_mode(target)


def validate_progressive_target(target: Path) -> str:
    """Validate the stable PCK Runtime contract needed by the bridge."""

    metadata = target / ".progressive"
    version_file = metadata / "VERSION"
    if not version_file.is_file():
        raise ManifestError("Progressive mode requires the canonical .progressive/VERSION marker.")
    version = version_file.read_text(encoding="utf-8").strip()
    if not version_is_compatible(version, PCK_VERSION_REQUIREMENT):
        raise ManifestError(
            f"PCK Runtime {version} is outside the supported range {PCK_VERSION_REQUIREMENT}."
        )
    profile = (metadata / "PROFILE").read_text(encoding="utf-8").strip() if (metadata / "PROFILE").is_file() else ""
    if profile not in {"standalone", "personal"}:
        raise ManifestError("Progressive mode requires .progressive/PROFILE to be standalone or personal.")
    adoption_state = (
        (metadata / "ADOPTION_STATE").read_text(encoding="utf-8").strip()
        if (metadata / "ADOPTION_STATE").is_file()
        else ""
    )
    if adoption_state != "ready":
        raise ManifestError(
            "PCK adoption must be ready before DevKits integration; finish PCK adoption first."
        )
    if not (target / "AGENTS.md").is_file():
        raise ManifestError("Progressive mode requires the PCK root AGENTS.md entrypoint.")
    return version


def backup_instruction(target: Path, instruction: Path) -> Path:
    backup_dir = target / ".agents-devkits/backups"
    backup_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    backup = backup_dir / f"{instruction.name}.{stamp}.backup"
    shutil.copyfile(instruction, backup)
    return backup


def persist_manifest_integration(manifest: Path, mode: str) -> None:
    provider = INTEGRATION_PROVIDERS[mode]
    block = f"integration:\n  mode: {mode}\n  provider: {provider}\n"
    content = manifest.read_text(encoding="utf-8")
    pattern = re.compile(
        r"^integration:\n  mode: (?:standard|progressive)\n"
        r"  provider: (?:agents-devkits|progressive-context-kit)\n",
        re.MULTILINE,
    )
    if pattern.search(content):
        updated = pattern.sub(block, content, count=1)
    elif re.search(r"^integration:\s*$", content, re.MULTILINE):
        raise ManifestError("Existing manifest integration block is not in the supported shape.")
    elif re.search(r"^agents:\s*$", content, re.MULTILINE):
        updated = re.sub(r"^agents:\s*$", f"{block}agents:", content, count=1, flags=re.MULTILINE)
    else:
        raise ManifestError("Existing manifest has no agents block for integration metadata.")
    manifest.write_text(updated, encoding="utf-8")


def render_snippet(agent: str, instruction_name: str, template_name: str = "INTEGRATION.md.template") -> str:
    content = (ROOT / "templates/project" / template_name).read_text(encoding="utf-8")
    return (content.replace("{{INSTRUCTION_FILE}}", instruction_name)
            .replace("{{MANIFEST_PATH}}", "agents-devkits.yaml")
            .replace("{{AGENT}}", agent))


def write_snippet(target: Path, agent: str, instruction_name: str, template_name: str = "INTEGRATION.md.template") -> None:
    snippet_dir = target / ".agents-devkits"
    snippet_dir.mkdir(exist_ok=True)
    content = render_snippet(agent, instruction_name, template_name)
    (snippet_dir / f"{agent}-integration.md").write_text(content, encoding="utf-8")


def install_routing_index(target: Path, refresh: bool) -> None:
    """Install the generated routing snapshot without maintaining it by hand."""

    destination = target / ".agents-devkits/ROUTING.md"
    destination.parent.mkdir(exist_ok=True)
    if destination.exists() and not refresh:
        current = ROOT / "docs/ROUTING.md"
        status = "current" if destination.read_bytes() == current.read_bytes() else "stale"
        print(f"Kept existing routing index ({status}): {destination}")
        return
    shutil.copyfile(ROOT / "docs/ROUTING.md", destination)
    print(f"{'Refreshed' if destination.exists() and refresh else 'Created'} routing index: {destination}")


def install_instruction(target: Path, agent: str, adopt: bool) -> None:
    template, name = adapter_for(agent)
    instruction = target / name
    marker_start = f"<!-- agents-devkits:{agent}:start -->"
    marker_end = f"<!-- agents-devkits:{agent}:end -->"
    if not instruction.exists():
        shutil.copyfile(template, instruction)
        print(f"Created: {instruction}")
        return
    if not adopt:
        write_snippet(target, agent, name)
        print(f"Left existing {instruction} unchanged; wrote integration snippet.")
        return
    content = instruction.read_text(encoding="utf-8")
    if standard_instruction_is_active(target, agent):
        print(f"Already adopted: {instruction}")
        return
    if marker_start in content or marker_end in content:
        raise ManifestError(f"Integration markers in {name} are incomplete or out of order; reconcile them first.")
    backup = backup_instruction(target, instruction)
    managed = "\n".join(template.read_text(encoding="utf-8").splitlines()[1:])
    instruction.write_text(f"{content.rstrip()}\n\n{marker_start}\n{managed}\n{marker_end}\n", encoding="utf-8")
    print(f"Backed up: {instruction} -> {backup}")
    print(f"Adopted: {instruction}")


def install_progressive_bridge(target: Path, adopt: bool) -> None:
    """Add a narrow, managed reference to DevKits without replacing PCK routing."""

    instruction = target / "AGENTS.md"
    marker_start = "<!-- agents-devkits:progressive:start -->"
    marker_end = "<!-- agents-devkits:progressive:end -->"
    if not adopt:
        write_snippet(target, "progressive", "AGENTS.md", "PROGRESSIVE-BRIDGE.md.template")
        print("Left PCK AGENTS.md unchanged; wrote progressive bridge snippet.")
        return
    content = instruction.read_text(encoding="utf-8")
    if (marker_start in content) != (marker_end in content):
        raise ManifestError("Progressive bridge markers are incomplete; reconcile AGENTS.md manually.")
    marker_pattern = re.compile(
        rf"\n?{re.escape(marker_start)}\n.*?\n{re.escape(marker_end)}\n?",
        re.DOTALL,
    )
    if (
        marker_start in content
        and PCK_AGENT_SENTINEL in content
        and content.find(PCK_AGENT_SENTINEL) < content.find(marker_start)
    ):
        print(f"Already adopted progressive bridge: {instruction}")
        return
    backup = backup_instruction(target, instruction)
    migrated = marker_start in content
    if migrated:
        content = marker_pattern.sub("\n", content, count=1).rstrip()
    if "<!-- PROJECT-SPECIFIC-INSTRUCTIONS -->" in content and PCK_AGENT_SENTINEL not in content:
        raise ManifestError("PCK preservation sentinel has incompatible whitespace in AGENTS.md.")
    if PCK_AGENT_SENTINEL not in content:
        content = f"{content.rstrip()}{PCK_AGENT_SENTINEL}"
    bridge = (ROOT / "templates/project/PROGRESSIVE-BRIDGE.md.template").read_text(encoding="utf-8")
    instruction.write_text(
        f"{content}{marker_start}\n{bridge.rstrip()}\n{marker_end}\n",
        encoding="utf-8",
    )
    print(f"Backed up: {instruction} -> {backup}")
    print(f"{'Migrated' if migrated else 'Adopted'} progressive bridge: {instruction}")


def command_init(args: argparse.Namespace) -> int:
    target = project_path(args.path)
    manifest = target / "agents-devkits.yaml"
    raw_manifest = load_yaml_subset(manifest) if manifest.is_file() else None
    if manifest.is_file():
        registry, capabilities = paths()
        validate_project_manifest(manifest, registry, capabilities)
    mode = resolve_project_mode(target, args.mode, raw_manifest)
    if mode == "progressive":
        pck_version = validate_progressive_target(target)
        print(f"PCK Runtime: {pck_version}")
    print(f"Project mode: {mode}")
    agents = ("codex", "claude") if args.agent == "both" else (args.agent,)
    if mode == "progressive":
        install_progressive_bridge(target, args.adopt)
    else:
        for agent in agents:
            install_instruction(target, agent, args.adopt)
    install_routing_index(target, args.refresh_routing)
    if not manifest.exists():
        template_name = "agents-devkits.ui.yaml" if args.ui else "agents-devkits.yaml"
        content = (ROOT / "templates/project" / template_name).read_text(encoding="utf-8")
        if args.agent != "both":
            content = content.replace("agents:\n  - codex\n  - claude", f"agents:\n  - {args.agent}")
        manifest.write_text(content, encoding="utf-8")
        print(f"Created: {manifest}")
    else:
        print(f"Kept existing manifest: {manifest}")
    persist_manifest_integration(manifest, mode)
    if args.ui:
        design_brief = target / "DESIGN.md"
        if design_brief.exists():
            print(f"Kept existing design brief: {design_brief}")
        else:
            template = ROOT / "templates/project/DESIGN.md.template"
            shutil.copyfile(template, design_brief)
            print(f"Created: {design_brief}")
    return 0


def project_relative_path(target: Path, value: str) -> Path:
    candidate = Path(value)
    if candidate.is_absolute() or ".." in candidate.parts or value == ".":
        raise ManifestError("Knowledge source must be a non-empty path relative to the project root.")
    resolved = (target / candidate).resolve()
    if not resolved.is_relative_to(target):
        raise ManifestError("Knowledge source must remain inside the project root.")
    return resolved


def command_knowledge_init(args: argparse.Namespace) -> int:
    target = project_path(args.path)
    manifest = target / "agents-devkits.yaml"
    if not manifest.is_file():
        raise ManifestError("Initialize the project runtime before creating a knowledge pack.")
    registry, capabilities = paths()
    manifest_data = validate_project_manifest(manifest, registry, capabilities)
    if "legacy_schema_version" in manifest_data:
        raise ManifestError("Upgrade the project manifest before adding a knowledge pack.")
    sources = [project_relative_path(target, source) for source in args.source]
    missing = [str(source.relative_to(target)) for source in sources if not source.exists()]
    if missing:
        raise ManifestError(f"Knowledge source does not exist: {', '.join(missing)}")
    content = manifest.read_text(encoding="utf-8")
    empty_knowledge = "knowledge:\n  packs: []"
    if "\nknowledge:" in f"\n{content}" and empty_knowledge not in content:
        raise ManifestError("Manifest already declares knowledge; add or update packs deliberately.")
    pack_path = target / ".agents-devkits/knowledge/design-system.md"
    if pack_path.exists():
        raise ManifestError(f"Knowledge pack already exists: {pack_path}")
    pack_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "templates/project/knowledge-design-system.md.template", pack_path)
    source_lines = "\n".join(f"        - {source.relative_to(target).as_posix()}" for source in sources)
    declaration = f"knowledge:\n  packs:\n    - id: design-system\n      kind: design-system\n      path: .agents-devkits/knowledge/design-system.md\n      sources:\n{source_lines}"
    manifest.write_text(
        f"{content.replace(empty_knowledge, declaration).rstrip()}\n"
        if empty_knowledge in content
        else f"{content.rstrip()}\n{declaration}\n",
        encoding="utf-8",
    )
    print(f"Created: {pack_path}")
    print(f"Declared design-system knowledge pack in: {manifest}")
    return 0


def declared_available(args: argparse.Namespace, target: Path) -> set[str]:
    available = {"repository"}
    if shutil.which("sh"):
        available.add("shell")
    available.update(args.capability)
    available.update(filter(None, (item.strip() for item in __import__("os").environ.get("AGENTS_DEVKITS_CAPABILITIES", "").split(","))))
    return available


def resolve_check_command(check: dict) -> Path | None:
    executable = shutil.which(check["command"])
    return Path(executable).absolute() if executable else None


def all_declared_checks(manifest: dict) -> list[dict]:
    checks = list(manifest["verification"]["baseline"])
    for condition in manifest["verification"]["conditions"]:
        checks.extend(condition.get("run", []))
    return checks


def standard_instruction_is_active(target: Path, agent: str) -> bool:
    template, name = adapter_for(agent)
    instruction = target / name
    if not instruction.is_file():
        return False
    content = instruction.read_text(encoding="utf-8")
    marker_start = f"<!-- agents-devkits:{agent}:start -->"
    marker_end = f"<!-- agents-devkits:{agent}:end -->"
    if marker_start in content or marker_end in content:
        _, start, after_start = content.partition(marker_start)
        body, end, _ = after_start.partition(marker_end)
        return bool(start and end and body.strip())
    # Earlier integration snippets used the same body without the markers.
    snippet = render_snippet(agent, name)
    legacy_body = snippet.split(marker_start, 1)[1].split(marker_end, 1)[0].strip()
    return template.read_text(encoding="utf-8").strip() in content or legacy_body in content


def integration_state(target: Path, manifest: dict) -> tuple[str, list[str]]:
    """Return the strict project integration state and actionable reasons."""

    states: list[str] = []
    details: list[str] = []
    routing = target / ".agents-devkits/ROUTING.md"
    if not routing.is_file():
        states.append("broken")
        details.append("routing snapshot is missing")
    elif routing.read_bytes() != (ROOT / "docs/ROUTING.md").read_bytes():
        states.append("stale")
        details.append("routing snapshot differs from this DevKits version")

    mode = manifest["integration"]["mode"]
    if mode == "progressive":
        try:
            validate_progressive_target(target)
        except ManifestError as error:
            states.append("broken")
            details.append(str(error))
        instruction = target / "AGENTS.md"
        content = instruction.read_text(encoding="utf-8") if instruction.is_file() else ""
        marker_start = "<!-- agents-devkits:progressive:start -->"
        marker_end = "<!-- agents-devkits:progressive:end -->"
        if marker_start not in content and marker_end not in content:
            snippet = target / ".agents-devkits/progressive-integration.md"
            states.append("pending" if snippet.is_file() else "broken")
            details.append("progressive bridge has not been adopted")
        elif (
            marker_start not in content
            or marker_end not in content
            or PCK_AGENT_SENTINEL not in content
            or content.find(PCK_AGENT_SENTINEL) > content.find(marker_start)
        ):
            states.append("broken")
            details.append("progressive bridge is outside the PCK-preserved suffix")
    else:
        for agent in manifest["agents"]:
            if standard_instruction_is_active(target, agent):
                continue
            snippet = target / f".agents-devkits/{agent}-integration.md"
            states.append("pending" if snippet.is_file() else "broken")
            details.append(f"{agent} instructions do not activate DevKits")

    if not states:
        return "active", details
    for state in ("broken", "pending", "stale"):
        if state in states:
            return state, details
    raise AssertionError("Unknown integration state")


def command_doctor(args: argparse.Namespace) -> int:
    target = project_path(args.path)
    registry, capabilities = paths()
    manifest = validate_project_manifest(target / "agents-devkits.yaml", registry, capabilities)
    mode = manifest["integration"]["mode"]
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    failures = 0
    print(f"ok   project mode: {mode}")
    state, state_details = integration_state(target, manifest)
    if state == "active":
        print("ok   integration state: active")
    else:
        print(f"miss integration state: {state}", file=sys.stderr)
        for detail in state_details:
            print(f"     {detail}", file=sys.stderr)
        failures += 1
    if version_is_compatible(version, manifest["platform"]["version"]):
        print(f"ok   platform version: {version}")
    else:
        print(f"miss platform version: {version} does not satisfy {manifest['platform']['version']}", file=sys.stderr)
        failures += 1
    available = declared_available(args, target)
    for level in REQUIREMENT_KEYS:
        for capability in manifest["capabilities"][level]:
            if capability in available:
                print(f"ok   {level} capability: {capability}")
            elif level == "required":
                print(f"miss required capability: {capability}", file=sys.stderr)
                failures += 1
            else:
                print(f"warn {level} capability unavailable: {capability}")
    for agent in manifest["agents"]:
        _, name = adapter_for(agent)
        instruction = target / name
        if instruction.is_file():
            print(f"ok   {agent} instructions: {instruction}")
        else:
            print(f"miss {agent} instructions: {instruction}", file=sys.stderr)
            failures += 1
        skill_root = Path.home() / (".codex/skills" if agent == "codex" else ".claude/skills")
        for skill in manifest["skills"]["include"]:
            if (skill_root / skill / "SKILL.md").is_file():
                print(f"ok   {agent} skill: {skill}")
            else:
                print(f"miss {agent} skill: {skill_root / skill}", file=sys.stderr)
                failures += 1
    for pack in manifest.get("knowledge", {}).get("packs", []):
        pack_path = project_relative_path(target, pack["path"])
        if pack_path.is_file():
            print(f"ok   knowledge pack: {pack_path}")
        else:
            print(f"miss knowledge pack: {pack_path}", file=sys.stderr)
            failures += 1
        for source in pack["sources"]:
            source_path = project_relative_path(target, source)
            if source_path.exists():
                print(f"ok   knowledge source: {source_path}")
            else:
                print(f"miss knowledge source: {source_path}", file=sys.stderr)
                failures += 1
    harness = manifest["verification"].get("harness")
    if harness:
        harness_path = project_relative_path(target, harness["path"])
        feature_map = project_relative_path(target, harness["feature_map"])
        if harness_path.is_file() and harness_path.stat().st_size > 0:
            print(f"ok   verification harness: {harness_path}")
        else:
            print(f"miss verification harness: {harness_path}", file=sys.stderr)
            failures += 1
        feature_index = feature_map / "README.md"
        if feature_map.is_dir() and feature_index.is_file() and feature_index.stat().st_size > 0:
            print(f"ok   verification feature map: {feature_map}")
        else:
            print(
                f"miss verification feature map: {feature_map} (requires a non-empty README.md)",
                file=sys.stderr,
            )
            failures += 1
    for check in all_declared_checks(manifest):
        if resolve_check_command(check):
            print(f"ok   verification command: {check['command']}")
        else:
            print(f"miss verification command: {check['command']}", file=sys.stderr)
            failures += 1
    if failures:
        return 1
    print("Doctor passed.")
    return 0


def mentions(text: str, *words: str) -> bool:
    """Match from a word boundary so that, for example, "trace" never counts as "race"."""

    return any(re.search(rf"\b{re.escape(word)}", text) for word in words)


def mentions_exactly(text: str, *words: str) -> bool:
    """Match a complete word, for terms whose prefix starts unrelated words."""

    return any(re.search(rf"\b{re.escape(word)}\b", text) for word in words)


# Words that denote data about a person. A generic collection term such as
# "analytics" or "tracking" only implies a privacy question when one of these
# is present; on its own it is ordinary product or issue work.
PERSONAL_DATA_SUBJECTS = (
    "personal",
    "personally identifiable",
    "pii",
    "identifiable",
    "device id",
    "device identifier",
    "advertising id",
    "email",
    "phone number",
    "ip address",
    "geolocation",
    "precise location",
    "cookie",
    "fingerprint",
    "behavior",
    "behaviour",
    "demographic",
    "biometric",
)


# Phrasing that asks for defects nobody has observed yet. Discovery of an unknown
# defect belongs to the exploratory QA owner, while a reported defect belongs to
# debugging, so these phrases select the former instead of the latter.
EXPLORATORY_QA_PHRASES = (
    "exploratory",
    "qa pass",
    "qa audit",
    "qa session",
    "qa sweep",
    "find bug",
    "find any bug",
    "find unknown",
    "look for bug",
    "search for bug",
    "hunt for bug",
    "hunt bug",
    "shake out bug",
    "try to break",
    "trying to break",
    "break it",
    "bug hunt",
    "bug bash",
    "regression hunt",
    "manual qa",
    "pre-release qa",
    "release qa",
    "qa engineer",
    "poke around",
    "unknown bug",
    "undiscovered",
)


# The rest of the verification family. Each tuple names the concern rather than a
# generic word, so ordinary work ("browser utils", "in contrast to") does not
# reach a QA owner.
BROWSER_FLOW_PHRASES = (
    "e2e",
    "end-to-end",
    "end to end",
    "playwright",
    "cypress",
    "selenium",
    "browser test",
    "in the browser",
    "in a real browser",
)

USABILITY_PHRASES = (
    "usability",
    "ux audit",
    "ux review",
    "user experience",
    "confusing",
    "hard to use",
    "hard to understand",
    "unintuitive",
    "not intuitive",
)

UX_RESEARCH_PHRASES = (
    "user research",
    "ux research",
    "research plan",
    "usability test",
    "moderated test",
    "interview guide",
    "interview users",
    "participant",
    "card sort",
    "tree test",
    "survey question",
)

FIGMA_SYNC_PHRASES = (
    "figma variable",
    "code connect",
    "figma parity",
    "figma sync",
    "sync tokens with figma",
    "component parity",
)

PROJECT_STATE_CHANGE_ADOPTION_PHRASES = (
    "reconcile this audit into the roadmap",
    "reconcile this audit with the roadmap",
    "incorporate this audit into the project plan",
    "turn this audit into the next phases",
    "update the project specs from this audit",
    "reconcile this implementation plan into the roadmap",
    "сверь этот аудит с дорожной картой",
    "внеси этот аудит в план проекта",
    "преврати этот аудит в следующие фазы",
    "обнови спецификации проекта по этому аудиту",
)


# README creation and substantial review need a separate fact from routine
# documentation edits. Keep the action adjacent to README so typo/link requests
# retain the existing direct-documentation route.
README_AUTHORING_ACTION = re.compile(
    r"\b(?:create|write|generate|rewrite|rebuild|redesign|audit|sync|synchronize|structure|"
    r"создай|напиши|сгенерируй|перепиши|переработай|переделай|синхронизируй)\s+"
    r"(?:(?:a|the|this|root|project|current|existing|этот|корневой)\s+){0,2}readme\b"
)
README_AUTHORING_PHRASES = (
    "readme audit",
    "readme architecture",
    "improve readme structure",
    "improve the readme structure",
    "improve readme information architecture",
    "update readme to reflect",
    "readme based on the repo",
    "readme based on the repository",
    "проведи аудит readme",
    "аудит readme",
    "улучши структуру readme",
    "обнови readme по проекту",
    "readme по репозиторию",
    "readme на основе репозитория",
)

# Match editorial actions next to the artifact so changelog upkeep, release
# readiness, and isolated prose repairs do not select the release-notes owner.
RELEASE_NOTES_AUTHORING_ACTION = re.compile(
    r"\b(?:create|write|prepare|draft|rewrite|rework|"
    r"создай|напиши|подготовь|перепиши|переработай)\s+"
    r"(?:(?:a|the|this|current|existing|github|эти|текущие)\s+){0,2}"
    r"(?:release notes|release announcement|release description|"
    r"заметки к релизу|описание релиза|анонс релиза)\b"
)


# The remaining routing facts, kept declarative so the derivation stays readable.
# Every phrase names a concern rather than a generic word, so ordinary work does
# not reach a specialist owner. Facts that need a guard are derived separately in
# task_facts.
FACT_PHRASES: tuple[tuple[str, tuple[str, ...]], ...] = (
    (
        "task.ambiguous",
        (
            "ambiguous",
            "unclear requirement",
            "requirements are",
            "not sure what we need",
            "what should it do",
            "define the scope",
            "scope this",
            "vague",
        ),
    ),
    (
        "task.product",
        (
            "product spec",
            "feature spec",
            "product requirement",
            "acceptance criteria",
            "user story",
            "user stories",
            "prd",
            "non-goals",
        ),
    ),
    (
        "task.existing_repository",
        (
            "understand the codebase",
            "understand this codebase",
            "how does this work",
            "how the code works",
            "explore the repo",
            "explore this repo",
            "walk me through",
            "where is this handled",
            "get familiar with",
            "explain the implementation",
        ),
    ),
    (
        "task.project_knowledge",
        (
            "knowledge pack",
            "project reference",
            "document the conventions",
            "record the conventions",
            "recurring project facts",
        ),
    ),
    (
        "task.roadmap_status",
        (
            "roadmap status",
            "full roadmap",
            "roadmap with checkboxes",
            "project progress roadmap",
            "what is done and what remains",
            "what's done and what remains",
        ),
    ),
    (
        "task.feature",
        (
            "new feature",
            "build a feature",
            "implement a feature",
            "ship a feature",
            "feature request",
            "add support for",
        ),
    ),
    (
        "task.execution_protocol",
        (
            "execute this approved plan with task briefs",
            "fresh context for each planned task",
            "resume this implementation plan after compaction",
            "batch these independent implementation tasks",
            "file-based handoff for this implementation plan",
        ),
    ),
    (
        "task.spec_quality_review",
        (
            "review this change for spec compliance and code quality",
            "separate spec and quality review",
            "scoped re-review of this fix",
            "re-review only this finding",
        ),
    ),
    (
        "task.quality_constraints",
        (
            "quality constraints",
            "quality bar",
            "enforceable quality",
            "quality gate policy",
            "lower the coverage threshold",
            "quality contract",
        ),
    ),
    (
        "task.adversarial_decision_review",
        (
            "adversarial review before implementation",
            "adversarial decision review",
            "fresh-context review",
            "challenge this decision before implementation",
            "try to disprove this plan",
        ),
    ),
    (
        "task.source_driven_implementation",
        (
            "verify against official docs",
            "verify against the official docs",
            "current official documentation",
            "source-driven implementation",
            "version-sensitive implementation",
            "documented pattern for",
        ),
    ),
    (
        "task.deprecation_lifecycle",
        (
            "retire the old service",
            "retire this service",
            "deprecation lifecycle",
            "deprecate and migrate consumers",
            "sunset this feature",
            "remove the legacy service",
        ),
    ),
    (
        "task.journey_mapping",
        (
            "journey map",
            "customer journey",
            "service blueprint",
            "empathy map",
            "story map",
        ),
    ),
    (
        "task.information_architecture",
        (
            "information architecture",
            "sitemap",
            "site map",
            "navigation structure",
            "nav structure",
            "menu structure",
            "content hierarchy",
            "url structure",
            "route structure",
            "taxonomy",
        ),
    ),
    (
        "task.art_direction",
        (
            "art direction",
            "visual direction",
            "visual identity",
            "look and feel",
            "design language",
            "mood board",
        ),
    ),
    (
        "task.design_aesthetic",
        (
            "aesthetic",
            "visual character",
            "style direction",
            "make it feel",
        ),
    ),
    (
        "task.design_system",
        (
            "design system",
            "design.md",
            "component library",
            "existing components",
            "ui conventions",
        ),
    ),
    (
        "task.design_tokens",
        (
            "design token",
            "semantic token",
            "token layer",
            "token scale",
            "color token",
            "colour token",
            "spacing scale",
        ),
    ),
    (
        "task.token_build",
        (
            "token build",
            "build the tokens",
            "style dictionary",
            "token pipeline",
            "dtcg",
            "generate css variables",
        ),
    ),
    (
        "task.component_spec",
        (
            "component spec",
            "component contract",
            "component anatomy",
            "variants and states",
            "component api",
        ),
    ),
    (
        "task.ui_code",
        (
            "implement the component",
            "implement this component",
            "build the component",
            "code the component",
            "implement the screen",
            "implement this screen",
            "build the screen",
        ),
    ),
    (
        "task.design_review",
        (
            "design review",
            "design critique",
            "critique the design",
            "critique this design",
            "review this design",
            "review the mockup",
        ),
    ),
    (
        "task.design_qa",
        (
            "design qa",
            "ui quality gate",
            "ui evidence",
            "consolidated qa report",
        ),
    ),
    (
        "task.responsive",
        (
            "responsive",
            "breakpoint",
            "viewport",
            "mobile layout",
            "tablet layout",
            "small screens",
        ),
    ),
    (
        "task.motion",
        (
            "animation",
            "animate",
            "animated",
            "motion design",
            "micro-interaction",
            "microinteraction",
            "easing",
            "keyframe",
        ),
    ),
    (
        "task.interface_refinement",
        (
            "polish the ui",
            "polish the interface",
            "feels unfinished",
            "feels unpolished",
            "craft pass",
            "refine the interface",
            "human interface guidelines",
        ),
    ),
    (
        "task.ux_writing",
        (
            "microcopy",
            "ux writing",
            "button label",
            "error message copy",
            "empty state copy",
            "tone of voice",
            "rewrite the copy",
            "copy for the",
        ),
    ),
    (
        "task.visual_qa",
        (
            "visual regression",
            "visual qa",
            "visually compare",
            "pixel",
            "matches the design",
            "match the design",
            "matches the mockup",
            "match the mockup",
            "looks wrong",
            "looks off",
        ),
    ),
    (
        "task.accessibility",
        (
            "accessibility",
            "a11y",
            "wcag",
            "screen reader",
            "keyboard navigation",
            "keyboard nav",
            "aria",
            "color contrast",
            "colour contrast",
            "contrast ratio",
            "focus order",
            "focus visible",
        ),
    ),
    (
        "task.performance",
        (
            "performance",
            "slow",
            "latency",
            "jank",
            "core web vitals",
            "lcp",
            "cls",
            "bundle size",
            "memory usage",
            "profil",
        ),
    ),
    (
        "task.code_review",
        (
            "code review",
            "review this change",
            "review the change",
            "review the diff",
            "review the pull request",
            "review the pr",
            "review my implementation",
            "review the implementation",
        ),
    ),
    (
        "task.release",
        (
            "ready to ship",
            "ready to merge",
            "ready to release",
            "release check",
            "release readiness",
            "can we ship",
            "before we release",
            "before we ship",
            "ship it",
        ),
    ),
)
AUTH_NEGATION_PATTERN = re.compile(
    r"(?:\b(?:do not|don't)\s+(?:change|modify|touch)\s+auth\b|"
    r"\b(?:не\s+(?:меня\w*|изменя\w*|трога\w*)\s+(?:авторизац\w*|аутентификац\w*))\b)",
    re.IGNORECASE,
)


def task_facts(task: str, changed: list[str], risks: list[str]) -> set[str]:
    text = task.lower()
    facts = {f"risk.{risk}" for risk in risks}
    auth_is_excluded = bool(AUTH_NEGATION_PATTERN.search(text))
    auth_is_mentioned = mentions_exactly(text, "auth", "authn", "authz", "auth0") or mentions(
        text, "oauth", "authoriz", "authoris", "authenticat", "авторизац", "аутентификац"
    )
    if any(word in text for word in ("readme", "documentation", "typo", "документац", "опечатк")):
        facts.add("task.documentation")
    if README_AUTHORING_ACTION.search(text) or mentions(text, *README_AUTHORING_PHRASES):
        facts.add("task.readme_authoring")
    if RELEASE_NOTES_AUTHORING_ACTION.search(text):
        facts.add("task.documentation")
        facts.add("task.release_notes_authoring")
    if not auth_is_excluded and (
        auth_is_mentioned or mentions(text, "permission", "secret", "payment")
    ):
        facts.add("task.security_sensitive")
    if not auth_is_excluded and auth_is_mentioned:
        facts.add("surface.auth")
    if mentions(text, *FIGMA_SYNC_PHRASES):
        facts.add("task.figma_sync")
    elif "figma" in text:
        facts.add("task.design_reference")
    if "notion" in text and any(word in text for word in ("affine", "edgeless", "canvas", "graph", "mind map", "block diagram")):
        facts.add("task.affine_notion_graph")
    if mentions(text, *PROJECT_STATE_CHANGE_ADOPTION_PHRASES):
        facts.add("task.project_state_change_adoption")
    exploratory_qa = mentions(text, *EXPLORATORY_QA_PHRASES)
    if exploratory_qa:
        facts.add("task.exploratory_qa")
    # "visual regression" is a fidelity concern owned by visual-qa, not a reported
    # defect, so it must not carry the defect fact on its own.
    defect_text = text.replace("visual regression", "")
    if "readme" in text:
        defect_text = defect_text.replace("broken link", "link")
    if any(word in defect_text for word in ("bug", "broken", "regression", "ошибк", "сломано", "регресси")) and not exploratory_qa:
        facts.add("task.bug")
    browser_flow = mentions(text, *BROWSER_FLOW_PHRASES)
    if browser_flow:
        facts.add("task.browser_flow")
    if any(word in text for word in ("test", "coverage")) and not browser_flow:
        facts.add("task.testing")
    if mentions(text, "verification harness", "real-surface harness", "verification feature map", "harness drift", "проверочный harness", "карта проверок"):
        facts.add("task.verification_harness")
    if mentions(
        text,
        "multi-model code review",
        "multimodel code review",
        "independent model code review",
        "adversarial code review",
        "мульти-модельное код-ревью",
        "независимое код-ревью моделями",
    ):
        facts.add("task.multi_model_adversarial_review")
    if mentions(
        text,
        "unattended decision trail",
        "decision trail for unattended work",
        "дневник решений для автономной работы",
        "журнал решений для длительной работы",
    ):
        facts.add("task.unattended_decision_trail")
    if mentions(
        text,
        "workflow learning",
        "post-run learning",
        "promote this workflow lesson",
        "разбор повторяющейся ошибки workflow",
        "закрепить урок процесса",
    ):
        facts.add("task.workflow_learning")
    for fact, phrases in FACT_PHRASES:
        if mentions(text, *phrases):
            facts.add(fact)
    if mentions_exactly(text, "inp"):
        facts.add("task.performance")
    # Obtaining real user evidence belongs to ux-research; the usability owner
    # audits an interface the agent exercised itself.
    if mentions(text, *UX_RESEARCH_PHRASES):
        facts.add("task.ux_research")
    elif mentions(text, *USABILITY_PHRASES):
        facts.add("task.usability")
    # "information architecture" is a structural concern, not software architecture.
    if mentions(text.replace("information architecture", ""), "architecture", "architectural", "system design", "module boundaries", "boundaries between", "how should we structure"):
        facts.add("task.architecture")
    if mentions(text, "blast radius", "impact analysis", "break if", "consumers", "depends on this"):
        facts.add("task.change_impact")
    if mentions(text, "storage", "stores", "database", "persisted", "persistence", "retention"):
        facts.add("task.data_storage")
    if mentions(text, "schema", "migration", "migrate", "backward compatib") and "design" not in text:
        facts.add("task.data_migration")
    if mentions(text, "race", "races", "concurren", "deadlock", "reentran", "interleav"):
        facts.add("task.concurrency")
    if mentions(text, "retry", "retries", "idempoten", "timeout", "rollback", "partial failure", "restart", "interrupt", "crash", "failover", "resilien"):
        facts.add("task.reliability")
    if mentions(text, "observab", "metric", "metrics", "trace", "traces", "telemetry", "diagnos") or mentions_exactly(
        text, "log", "logs", "logging", "logged"
    ):
        facts.add("task.observability")
    if mentions(
        text,
        "privacy",
        "personal data",
        "personally identifiable",
        "pii",
        "gdpr",
        "ccpa",
        "consent",
        "telemetry",
        "session replay",
        "tracking pixel",
        "data retention",
        "data deletion",
        "right to be forgotten",
        "right to erasure",
        "anonymi",
        "pseudonymi",
        "opt out",
        "opt-out",
    ) or (
        mentions(text, "analytics", "tracking", "tracker", "crash report", "event data")
        and mentions(text, *PERSONAL_DATA_SUBJECTS)
    ):
        facts.add("task.privacy")
    if mentions(text, "third-party api", "third party api", "external api", "api integration", "webhook", "rate limit", "quota", "pagination", "sdk"):
        facts.add("task.api_integration")
    if any(path.startswith(("src/ui/", "app/ui/", "components/")) for path in changed):
        facts.add("task.ui")
    return facts


def condition_matches(condition: dict, changed: list[str], risks: set[str], available: set[str]) -> bool:
    when = condition["when"]
    if "paths" in when and not any(fnmatch.fnmatch(path, pattern) for path in changed for pattern in when["paths"]):
        return False
    if "risks" in when and not set(when["risks"]) <= risks:
        return False
    return "capabilities" not in when or set(when["capabilities"]) <= available


def evidence_item(check: dict, status: str, source: str, reason: str | None = None) -> dict:
    item = {"id": check["id"], "kind": check.get("kind", "test"), "status": status, "source": source, "command": [check["command"], *check.get("args", [])]}
    if reason:
        item["reason"] = reason
    return item


def command_verify(args: argparse.Namespace) -> int:
    target = project_path(args.path)
    registry, capabilities = paths()
    manifest = validate_project_manifest(target / "agents-devkits.yaml", registry, capabilities)
    available = declared_available(args, target)
    facts = task_facts(args.task, args.changed, args.risk)
    risks = set(args.risk)
    if "task.security_sensitive" in facts:
        risks.add("security")
    if "task.ui" in facts:
        risks.add("ui")
    selected = list(manifest["verification"]["baseline"])
    reviews: set[str] = set()
    for condition in manifest["verification"]["conditions"]:
        if condition_matches(condition, args.changed, risks, available):
            selected.extend(condition.get("run", []))
            reviews.update(condition.get("require_reviews", []))
    evidence = []
    for check in selected:
        executable = resolve_check_command(check)
        if executable is None:
            evidence.append(evidence_item(check, "unavailable", "environment", "command is not on PATH"))
            continue
        command_args = check.get("args", [])
        # Windows can invoke a command shim through cmd.exe even with shell=False.
        if (sys.platform == "win32" and executable.suffix.lower() in {".bat", ".cmd"}
                and any(re.search(r'[&|<>^()%!"\r\n]', arg) for arg in command_args)):
            reason = "Windows batch commands cannot receive shell metacharacters in args; use a native executable"
            evidence.append(evidence_item(check, "unavailable", "environment", reason))
            continue
        try:
            result = subprocess.run(
                [str(executable), *command_args],
                cwd=target,
                check=False,
                capture_output=args.json,
                text=args.json,
                errors="replace" if args.json else None,
            )
        except (OSError, ValueError) as error:
            evidence.append(evidence_item(check, "unavailable", "environment", f"could not start command: {error}"))
            continue
        item = evidence_item(check, "passed" if result.returncode == 0 else "failed", "executed")
        if args.json and (result.stdout or result.stderr):
            item["output"] = {"stdout": result.stdout, "stderr": result.stderr}
        evidence.append(item)
    if any(item["status"] in {"failed", "unavailable"} for item in evidence):
        status = "failed"
    elif reviews:
        status = "reviews_pending"
    elif not evidence:
        status = "no_checks"
    else:
        status = "passed"
    envelope = {"status": status, "evidence": evidence, "required_reviews": sorted(reviews)}
    if args.json:
        print(json.dumps(envelope, sort_keys=True))
    else:
        for item in evidence:
            reason = f" ({item['reason']})" if "reason" in item else ""
            print(f"{item['status']}: {item['id']}{reason}")
        if reviews:
            print("Required specialist reviews:", ", ".join(sorted(reviews)))
        if not evidence:
            print("No verification commands selected.")
        print(f"Verification status: {status}")
    return int(status == "failed" or (args.strict and status != "passed"))


def command_route(args: argparse.Namespace) -> int:
    registry, _ = paths()
    facts = task_facts(args.task, args.changed, args.risk)
    facts.update(args.fact)
    print(json.dumps({"facts": sorted(facts), **resolve_route(registry, facts)}, sort_keys=True))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "doctor", "verify"):
        command = commands.add_parser(name)
        command.add_argument("--path", default=".")
        command.add_argument("--capability", action="append", default=[])
        command.add_argument("--with-capability", dest="capability", action="append")
    init = commands.choices["init"]
    init.add_argument("--agent", choices=("codex", "claude", "both"), default="both")
    init.add_argument("--adopt", action="store_true")
    init.add_argument("--ui", action="store_true", help="add the opt-in UI brief and UI quality profile")
    init.add_argument("--refresh-routing", action="store_true", help="replace the generated project routing snapshot")
    init.add_argument("--mode", choices=("auto", "progressive", "standard"), default="auto", help="auto-detect Progressive Context Kit or select an integration mode")
    verify = commands.choices["verify"]
    verify.add_argument("--changed", action="append", default=[])
    verify.add_argument("--risk", action="append", default=[])
    verify.add_argument("--task", default="")
    verify.add_argument("--json", action="store_true")
    verify.add_argument("--strict", action="store_true", help="require checks to run and pass with no pending specialist reviews")
    route = commands.add_parser("route")
    route.add_argument("--task", default="")
    route.add_argument("--changed", action="append", default=[])
    route.add_argument("--risk", action="append", default=[])
    route.add_argument("--fact", action="append", default=[])
    knowledge = commands.add_parser("knowledge")
    knowledge_actions = knowledge.add_subparsers(dest="knowledge_action", required=True)
    knowledge_init = knowledge_actions.add_parser("init", help="create an opt-in design-system knowledge-pack scaffold")
    knowledge_init.add_argument("--path", default=".")
    knowledge_init.add_argument("--source", action="append", required=True, help="project-relative design-system source path; repeatable")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        if args.command == "knowledge":
            return {"init": command_knowledge_init}[args.knowledge_action](args)
        return {"init": command_init, "doctor": command_doctor, "verify": command_verify, "route": command_route}[args.command](args)
    except (ManifestError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
