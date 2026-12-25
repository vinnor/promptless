#!/usr/bin/env python3
"""Zero-dependency integrity, manifest, and anti-pattern checker for promptless.

Checks:
1. skills/promptless/SKILL.md exists, has valid YAML frontmatter, stays <= 100 lines,
   and no duplicate root SKILL.md exists (prevents full-repo copies via `npx skills add`).
2. Prompt code blocks in SKILL.md and README.md contain zero frontier anti-patterns.
3. .claude-plugin/plugin.json and marketplace.json validate required schema fields
   (and forbid string `"skills"` overrides that break auto-discovery).
4. evals/cases.json parses cleanly with unique IDs and required rubric fields (schema check only).
5. Every relative Markdown link and image in README.md resolves to an existing file.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_SKILL_LINES = 100

FORBIDDEN_PROMPT_PATTERNS = [
    (r"(?i)\b(?:be ambitious|surprise me|push the limits)\b", "generic motivational filler"),
    (r"(?im)^\s*\[?(?:goal|boundaries|done check|bar)\s*:", "visible template field"),
    (r"\bCRITICAL\b", "shouting keyword CRITICAL"),
    (r"\bIMPORTANT\b", "shouting keyword IMPORTANT"),
    (r"\bYOU MUST\b", "ALL CAPS shouting YOU MUST"),
    (r"(?i)\bthink step by step\b", "legacy thinking hack 'think step by step'"),
    (r"(?i)\bthink hard(?:er)?\b", "legacy thinking hack 'think hard'"),
    (r"(?i)\bbe (?:extra )?thorough\b", "legacy over-verification hack 'be thorough'"),
    (r"(?i)\bdouble[- ]check\b", "legacy over-verification hack 'double-check'"),
    (r"(?i)\bdon'?t be lazy\b", "legacy anti-laziness hack"),
    (r"(?i)\bproduction[- ]quality\b", "vague quality pressure 'production-quality'"),
    (r"(?i)\bworld[- ]class\b", "vague quality pressure 'world-class'"),
    (r"(?i)<thinking>", "reasoning-extraction tag '<thinking>'"),
]


def check_frontmatter(text: str, path: pathlib.Path, errors: list[str]) -> None:
    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n", text)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return
    fm = m.group(1)
    if not re.search(r"^name:\s*promptless\s*$", fm, re.M):
        errors.append(f"{path.relative_to(ROOT)}: frontmatter missing 'name: promptless'")
    if not re.search(r"^description:\s*.{20,}", fm, re.M):
        errors.append(f"{path.relative_to(ROOT)}: frontmatter missing meaningful 'description'")


def check_skills(errors: list[str]) -> None:
    root_skill = ROOT / "SKILL.md"
    pkg_skill = ROOT / "skills" / "promptless" / "SKILL.md"

    if root_skill.exists():
        errors.append("Unexpected root SKILL.md exists (keep only skills/promptless/SKILL.md so `npx skills add` installs cleanly)")

    if not pkg_skill.exists():
        errors.append("Missing required skill file: skills/promptless/SKILL.md")
        return

    text = pkg_skill.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > MAX_SKILL_LINES:
        errors.append(f"skills/promptless/SKILL.md is {len(lines)} lines (limit {MAX_SKILL_LINES})")

    check_frontmatter(text, pkg_skill, errors)


def lint_prompt_blocks(path: pathlib.Path, errors: list[str], require_blocks: bool = True) -> None:
    text = path.read_text(encoding="utf-8")
    blocks = re.findall(r"```text\r?\n([\s\S]*?)\r?\n```", text)
    if require_blocks and not blocks:
        errors.append(f"{path.relative_to(ROOT)}: no ```text prompt code blocks found")
        return
    for idx, block in enumerate(blocks, 1):
        # Skip CLI command snippets like `/plugin marketplace add ...`
        if block.strip().startswith("/plugin "):
            continue
        for pattern, label in FORBIDDEN_PROMPT_PATTERNS:
            if re.search(pattern, block):
                errors.append(f"{path.relative_to(ROOT)} block #{idx}: contains {label}")


def check_prompt_examples(errors: list[str]) -> None:
    for path in (ROOT / "skills" / "promptless" / "SKILL.md", ROOT / "README.md"):
        if path.exists():
            lint_prompt_blocks(path, errors)


def check_manifests_and_cases(errors: list[str]) -> None:
    # 1. plugin.json
    plugin_path = ROOT / ".claude-plugin" / "plugin.json"
    if not plugin_path.exists():
        errors.append("Missing .claude-plugin/plugin.json")
    else:
        try:
            plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f".claude-plugin/plugin.json: invalid JSON ({exc})")
        else:
            for field in ("name", "version", "description", "license"):
                if not isinstance(plugin.get(field), str) or not plugin[field].strip():
                    errors.append(f".claude-plugin/plugin.json: missing non-empty string '{field}'")
            if "skills" in plugin:
                errors.append(".claude-plugin/plugin.json: omit 'skills' field so standard skills/ auto-discovery works without duplicate loading")

    # 2. marketplace.json
    mkt_path = ROOT / ".claude-plugin" / "marketplace.json"
    if not mkt_path.exists():
        errors.append("Missing .claude-plugin/marketplace.json")
    else:
        try:
            mkt = json.loads(mkt_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f".claude-plugin/marketplace.json: invalid JSON ({exc})")
        else:
            if not isinstance(mkt.get("name"), str) or not mkt["name"].strip():
                errors.append(".claude-plugin/marketplace.json: missing 'name'")
            if not isinstance(mkt.get("owner"), dict) or not mkt["owner"].get("name"):
                errors.append(".claude-plugin/marketplace.json: missing 'owner.name'")
            plugins = mkt.get("plugins")
            if not isinstance(plugins, list) or not plugins:
                errors.append(".claude-plugin/marketplace.json: missing non-empty 'plugins' array")
            else:
                for p in plugins:
                    for field in ("name", "source", "description"):
                        if not isinstance(p.get(field), str) or not p[field].strip():
                            errors.append(f".claude-plugin/marketplace.json: plugin entry missing '{field}'")

    # 3. evals/cases.json (schema validation only; does not execute LLM runs)
    cases_path = ROOT / "evals" / "cases.json"
    if not cases_path.exists():
        errors.append("Missing evals/cases.json")
    else:
        try:
            cases = json.loads(cases_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"evals/cases.json: invalid JSON ({exc})")
        else:
            if not isinstance(cases, list) or len(cases) < 8:
                errors.append("evals/cases.json: expected a list of at least 8 eval case specs")
            else:
                ids = set()
                for item in cases:
                    for field in ("id", "mode", "user_input", "must_include_concepts", "must_avoid", "max_sentences"):
                        if field not in item:
                            errors.append(f"evals/cases.json: case missing '{field}'")
                    cid = item.get("id")
                    if cid in ids:
                        errors.append(f"evals/cases.json: duplicate case id '{cid}'")
                    ids.add(cid)


def check_readme_links(errors: list[str]) -> None:
    readme = ROOT / "README.md"
    if not readme.exists():
        errors.append("Missing README.md")
        return
    text = readme.read_text(encoding="utf-8")
    targets = re.findall(r"\]\(([^)]+)\)", text) + re.findall(r'src="([^"]+)"', text)
    for target in targets:
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        resolved = (ROOT / target).resolve()
        if not resolved.exists():
            errors.append(f"README.md broken local path: {target}")


def main() -> int:
    errors: list[str] = []
    check_skills(errors)
    check_prompt_examples(errors)
    check_manifests_and_cases(errors)
    check_readme_links(errors)

    if errors:
        print("FAIL — promptless checks failed:")
        for e in errors:
            print(f"  - {e}")
        return 1

    skill_lines = len((ROOT / "skills" / "promptless" / "SKILL.md").read_text(encoding="utf-8").splitlines())
    cases_count = len(json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8")))
    print(
        f"PASS — skills/promptless/SKILL.md ({skill_lines} lines), SKILL & README prompts clean, "
        f"plugin/marketplace schemas valid, README links OK, {cases_count} eval case specs valid (schema only)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
