<p align="center">
  <img src="assets/banner.png" alt="promptless: let AI write your prompts" width="100%" />
</p>

# promptless

### Type a messy idea. Get a prompt worth sending.

A skill for Claude Code, Codex, Antigravity or any AI chat. It writes the prompt, you paste it into the chat that does the work.

**You type:**
> 3d old bookshop i can walk around in, in the browser

**You get:**
```text
Build a 3D secondhand bookshop I can walk around in, in the browser.

Make it look incredible. The light, the books and the wood should feel like I'm
standing in a real one. Put something worth looking at in every corner.

How you build it is up to you. When it's done, walk around inside and fix anything
that doesn't look good yet.
```

**It's not** a prompt library, a template to fill in or another app. It's [one file](skills/promptless/SKILL.md), under 100 lines, MIT licensed.

## Install

Paste this into Claude Code, Codex or Antigravity:

```text
Install the promptless skill from:
https://raw.githubusercontent.com/vinnor/promptless/main/skills/promptless/SKILL.md

Save it as promptless/SKILL.md in this environment's global skills folder, then tell me how to use it.
```

Then open a new chat, type `/promptless` or say "use promptless", and write your idea.

<details>
<summary>Other ways to install</summary>

**Skills CLI**

```bash
npx skills add vinnor/promptless
```

**Claude Code plugin**

```text
/plugin marketplace add vinnor/promptless
/plugin install promptless@promptless
```

**Claude.ai, ChatGPT or Gemini:** paste the contents of [SKILL.md](skills/promptless/SKILL.md) into a new chat.

</details>

## What you can bring

| You bring | You get |
|---|---|
| A clear idea | One short prompt, right away |
| A vague idea | A few questions first, then the prompt |
| A big job, like an overnight run | A few short messages in turn: check what the model understood, fix what it got wrong, then start |
| A chat that went wrong | The message that gets it back on track |

## Why it works

The model already knows how to do the job. **It doesn't know how good you want it.** So the prompt says that, and says where it should show:

- **"Make it look incredible"** says how good. Models often keep visual work simple unless you ask for more.
- **"The light, the books and the wood"** says where. Otherwise the model picks where to put the effort.
- **"How you build it is up to you"** leaves the method to the model, which is the part it's good at.
- **"Walk around inside and fix anything…"** makes it look at its own work before calling it done.

The [skill file](skills/promptless/SKILL.md) has more examples for code, writing, big jobs and stuck chats.

## Sources

- [Anthropic's Opus 5.6 prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6): visual work stays simple unless you ask for more.
- [Anthropic's Opus 5.5 prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5): when something must be avoided, name it.
- [Driftproof report 023](https://driftproofhq.com/reports/023/): asking questions in rounds caught more unstated wishes.

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)
