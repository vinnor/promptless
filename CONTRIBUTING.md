# Contributing to promptless

Contributions are welcome, especially real-world examples, eval specs, and updates when new frontier models shift prompting behavior.

## Core Rule

`skills/promptless/SKILL.md` must stay lean (**under 100 lines**), plain-spoken, and free of legacy prompt bloat (`ALL CAPS`, `think step by step`, `be thorough`, vague `production-quality` rules). If a model already knows something, leave it out.

## How to Contribute

1. **Edit the single source of truth:** `skills/promptless/SKILL.md` (do not add a duplicate root `SKILL.md`).
2. **Improve an example or add an eval spec:** examples live inside `SKILL.md`, each with a "why it works" line. Scenarios go in `evals/cases.json`.
3. **Run the checks before opening a PR:**

```bash
python evals/check.py
```

All checks run automatically in CI on every pull request.
