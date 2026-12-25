# Changelog

All notable changes to `promptless` are documented here.

## [0.1.0] - 2026-12-25

### Added
- Single-file `skills/promptless/SKILL.md` (<100 lines): writes a new prompt, a short run of messages for a big job, or the next message for a stuck chat, built around how good the result has to be.
- One-prompt AI install flow (Claude Code, Antigravity, Codex), `npx skills add vinnor/promptless`, and `.claude-plugin/` manifests for Claude Code plugin/marketplace installation.
- Five worked examples inside the skill (visual, code, writing, big job, stuck chat), each with a note on why it works.
- Evaluation rubric (`evals/cases.json`), zero-dependency integrity/schema/anti-pattern checker (`evals/check.py`), and GitHub Actions CI workflow.
- Light editorial hero banner (`assets/banner.png`, `1280x640`, also used as GitHub Social Preview) and brand logo (`assets/logo.png`).
