---
name: ai-workstation-architect
description: Use when a user wants to prepare a Windows, Linux or macOS PC for AI work by installing curated agent CLIs, skills, MCP configuration or project instructions, with review and human approval.
---
# AIStackPilot (AI Workstation Architect)

Install only the curated plugins in `catalog/plugins.json`. Treat each operation as a change to the user's machine, never as permission to run arbitrary third-party code.

## Workflow

1. Resolve this skill's root (the folder containing this file). Run `python scripts/aiwa.py scan` (`python3` on Linux/macOS) on the user's actual PC. If you cannot access that PC, give the local launcher instead of claiming an installation.
2. Ask only for missing choices: which plugins, and which absolute project folder if `autopilot-kit` is wanted. The default shortlist is in `aiwa.DEFAULT`. No profiles, levels, models, cloud spend or API keys are assumed.
3. Show `python scripts/aiwa.py list` and generate a reviewable plan with `python scripts/aiwa.py plan --include ID ... --project PATH`. Open the checklist with `checklist plan.json` or the local dashboard (`web`). Show exact commands, file writes, detected tools, modes and unknowns.
4. **The human types the displayed `INSTALL <12-character code>` themselves.** Never type it for them, call `apply` directly, simulate a terminal, or treat "install it" as approval. Any change requires a fresh plan and a fresh approval.
5. Run `apply plan.json` only in the user's own interactive session. Report results with `doctor`, separating completed, failed and unverified actions. Do not claim vendor tools work from an exit code alone.
6. Use `install-skill claude|codex|opencode|gemini` only with the user's confirmation and never overwrite an existing skill. Explain that the approved plan installs user-level skills and registers selected MCP servers with Codex. Use plan --export-only for inactive exports instead. Never paste secrets into plans, files or chat.

## Limits

`SKILL.md`, `README.md`, `scripts/` and `catalog/` are the whole skill. There are no repository clones, model downloads, vendor setup scripts, maintenance commands or automatic plugin discovery. See `README.md` for the plugin list and tested limits.
