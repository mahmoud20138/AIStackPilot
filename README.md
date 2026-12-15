# AIStackPilot v0.1.1

**From a fresh PC to a complete AI workstation.**

Formerly AI Workstation Architect (AIWA). The existing `aiwa.py` CLI, `AIWA_HOME` environment variable and skill identifier remain unchanged for compatibility.

An approval-gated, role-based AI workstation bootstrapper and portable Agent Skill. It runs locally with Python 3.10+ (no additional Python packages for the core). No tools are installed when you open the dashboard or generate a plan.

## Install with an AI agent or npm

**Agent Skill (recommended):** requires Git, Python 3.10+ and a compatible local agent. The optional [Skills CLI](https://github.com/vercel-labs/skills) currently requires Node.js 22.20+. Review this repository and the third-party CLI before running it. The interactive installer asks which agents and scope to use; omit `-g` for project-only installation.

```sh
# Any supported agent (interactive selection)
npx skills add mahmoud20138/AIStackPilot -g
# Codex
npx skills add mahmoud20138/AIStackPilot -g -a codex
# Claude Code
npx skills add mahmoud20138/AIStackPilot -g -a claude-code
# OpenCode / Gemini CLI / Cursor
npx skills add mahmoud20138/AIStackPilot -g -a opencode
npx skills add mahmoud20138/AIStackPilot -g -a gemini-cli
npx skills add mahmoud20138/AIStackPilot -g -a cursor
```

Restart or refresh the agent, then ask it: **Use the ai-workstation-architect skill to scan my PC, recommend an AI stack for my role, and show the complete plan before I approve anything.** This installs the skill, not the entire AI workstation. A cloud-only agent cannot install software on your local PC without authorized terminal access.

**Install from GitHub with npm:** requires Node.js 18+, Git and Python 3.10+. The package has no npm dependencies or automatic installation lifecycle scripts.

```sh
npm install -g --ignore-scripts github:mahmoud20138/AIStackPilot
aistackpilot web
```

Run `aistackpilot` without arguments to open the dashboard. All existing Python CLI commands are available, including `aistackpilot scan`, `aistackpilot tui`, `aistackpilot doctor` and `aistackpilot install-skill codex` (or `claude`, `opencode`, `gemini`). If PowerShell blocks npm's generated `.ps1` shim, use `npm.cmd` and `aistackpilot.cmd` instead. To remove the launcher, use `npm uninstall -g aistackpilot`; this does not remove tools previously approved and installed by AIStackPilot.

**Manual agent installation:** clone this repository, inspect it, then run `python scripts/aiwa.py install-skill codex` (or `claude`, `opencode`, `gemini`). For another Agent Skills-compatible client, copy the root `SKILL.md`, `README.md`, `scripts/` and `catalog/` into its documented skill directory under `ai-workstation-architect`. For agents without skill support, open the cloned project and ask the agent to read `SKILL.md` and follow the workflow. Do not let the agent enter the approval phrase on your behalf.

## Maintainer releases

Run `npm run check:package` to pack, install offline in a temporary directory and test the packaged CLI. See the [release guide](docs/RELEASING.md) for first publication and automated releases.

## Start

Extract the GitHub-ready ZIP. Windows PowerShell: `py -3 scripts/aiwa.py web`. Linux/macOS: `python3 scripts/aiwa.py web`. The browser opens a localhost-only dashboard. Select categories, level, individual tools and optional models. Review commands, then type the exact approval phrase yourself. Close the terminal when finished. If Python is missing, obtain it from https://www.python.org/downloads/ using the official installer and re-open the terminal. On Windows, ensure Python is on PATH. Do not run as administrator by default.

For the separate standalone `.py` launcher: run `py -3 AIWA-Standalone.py` or `python3 AIWA-Standalone.py`. It extracts its embedded source to a temporary local directory and opens the same dashboard. Installed artifacts and journal remain under `~/.aiwa` (or `AIWA_HOME`). This is a portable Python script, not a native EXE/DMG or OS installer.

## CLI examples

Use `python3` or `py -3` as appropriate in place of `python`.

```sh
python scripts/aiwa.py scan
python scripts/aiwa.py tui
python scripts/aiwa.py plan --profiles ai-engineering rag-knowledge --level pro --out plan.json
python scripts/aiwa.py plan --profiles art-design content-creation --level mid --exclude docker --out creative.json
python scripts/aiwa.py apply plan.json
python scripts/aiwa.py doctor
python scripts/aiwa.py history
python scripts/aiwa.py discover
python scripts/aiwa.py plan --profiles ai-engineering --level pro --live --out live-plan.json
python scripts/aiwa.py export-profile plan.json portable.json
python scripts/aiwa.py import-profile portable.json --out target-plan.json
python scripts/aiwa.py resume RUN_ID --out resume.json
python scripts/aiwa.py repair RUN_ID --out repair.json
python scripts/aiwa.py update RUN_ID --out update.json
python scripts/aiwa.py rollback RUN_ID
python scripts/aiwa.py uninstall RUN_ID
python scripts/aiwa.py install-skill codex
python scripts/aiwa.py install-skill claude
python scripts/aiwa.py install-skill opencode
python scripts/aiwa.py install-skill gemini
python scripts/aiwa.py add-mcp codex mcp-openai-docs
python scripts/aiwa.py add-mcp claude mcp-context7
python scripts/aiwa.py providers
```

The `apply` command requires an interactive terminal. The web dashboard has its own exact approval phrase and local request token. `resume`/`repair` produce a new plan for failed, pending or omitted actions; apply it only after review. A partially created directory is not overwritten. Quarantine a failed owned directory after inspecting it, and ensure no process is running before addressing a stale `install.lock`. `update` replans against the current catalog; it does not upgrade existing packages. Rollback/uninstall move AIWA-owned source, venv and export directories to quarantine; global packages, models, extensions, containers, API connections and client registrations require vendor removal. The JSON journal is a local change log, not a full disk or system restore point.

### Offline source bundles

On an online PC, plan and run `python scripts/aiwa.py bundle plan.json ./bundle` (separate approval). Transfer the folder and this project to the offline PC. Create a plan with `--offline`, matching source selection; then run `python scripts/aiwa.py apply offline-plan.json --bundle ./bundle`. SHA-256 verifies local source bundles against their manifest; transfer the manifest via a trusted channel. OS packages, model weights, npm packages, Python wheels and container images are not bundled by this version. Supply those using vendor-specific offline procedures.

## Catalog and roles

- 500 distinct offline candidate repository names across 11 role groups; the list is an unverified seed, **not** a verified current worldwide top-500 ranking. `discover` uses GitHub's search API across 11 topics, excludes forks/archives, sorts by stars, and only replaces the live list when all queries succeed and at least 500 unique results exist. Partial results are saved separately. Metadata is not a security audit. No dynamic repository is executed automatically. Review last push, license, maintenance and alternatives before adopting.
- Base/Mid/Pro/Pro Max target up to 20/50/100/200 recommendations. More or fewer are possible when selected manually or when a profile has limited matches. Categories: AI engineering, RAG/knowledge, software engineering, art/design, content creation, research/data, automation/business, MCP/agents, security/privacy, local AI/beginners, game development.
- The separate recipe catalog includes native packages, isolated Python environments, coding CLIs, editor extensions, Docker image pulls, MCP/skill/provider exports and manual GUI installers. Some entries require the user to install a prerequisite or follow vendor instructions. Not all 500 repositories are applications. All source checkouts are scanned heuristically for selected risky installer patterns and remain source-only. All recipe versions and model tags are floating, unless vendor-managed. For production, pin and verify versions and package provenance before approving.
- Paid products are allowed as manual options but no subscription, purchases, or cloud calls are initiated by AIWA. Price, license and exact disk requirements may be unknown; check before approving. Windows uses Winget where available, macOS Homebrew, Debian-like Linux APT; other distributions and missing package managers require manual setup. No automatic sudo, GPU driver, CUDA or system Python replacement.

## Hardware, compatibility and credentials

RAM, disk, OS, CPU and NVIDIA VRAM are detected where possible; Apple unified memory is recognized. AMD/Intel GPU VRAM is not detected in this release. Model fit is estimated conservatively and checked again before apply; context length, quantization, runtime overhead, other workloads, disk and drivers still affect fit. Heavy Python/container recipes are blocked when RAM/disk are unknown or below a conservative minimum. There is no guarantee that every selected application will run. `doctor` reports runtime versions, basic version/dependency checks and unknowns; health score is the share of nonmanual actions with passed checks, not an inference benchmark or certification. Existing venvs are not overwritten. Native package managers can still change shared dependencies; review their own prompts. Python installs use binary wheels only in separate venvs; npm lifecycle scripts are disabled (some CLIs may require follow-up setup). Ollama uses its existing common store; installed tags are skipped; cross-runtime weight deduplication is not implemented.

Provider discovery checks presence of known environment keys without revealing values. Optional secure storage: install the `keyring` Python package yourself into the interpreter running AIWA, configure an approved OS credential backend (Windows Credential Locker, macOS Keychain, Secret Service or KWallet), then `python scripts/aiwa.py store-key OpenAI`. `run-agent OpenAI codex` injects the stored credential only into the explicitly approved client process environment; the client and its subprocesses can access it. Prefer vendor login where supported. Never paste keys into chat, manifests or the dashboard. Presence is not authentication. No provider API charges are triggered by discovery.

MCP configuration snippets are generated under exports. Remote registration with separate approval supports Codex, Claude Code and Gemini CLI; OpenCode receives an example for review, not automatic config edits. Local MCP servers must be inspected and activated separately. No generic support for every client or cloud-hosted agent. Skill-copy support targets common client locations and refuses overwrite; client versions may require other locations. An Agent Skills ZIP (`.skill`) is also provided, but upload acceptance depends on the client. It does not grant host OS access to cloud agents.

## Sources for integration contracts

- GitHub Search API: https://docs.github.com/en/rest/search/search
- Agent Skills format: https://agentskills.io/specification
- Codex MCP: https://learn.chatgpt.com/docs/extend/mcp
- OpenAI docs MCP: https://developers.openai.com/resources/docs-mcp
- Claude Code MCP: https://code.claude.com/docs/en/mcp
- OpenCode skills: https://opencode.ai/docs/skills/
- Gemini MCP: https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md

## Verification

Run `python -m unittest discover -s tests -v`. The automated tests exercise catalog integrity, plan validation, approval, hardware thresholds, source-only isolation, offline bundle checks, provider redaction and other safety functions. They do not run actual third-party installations or test every supported operating system. Review `docs/STATUS.md` for coverage and remaining gaps. This project is an early usable bootstrapper; inspect and test recipes on a disposable machine before large installs.
