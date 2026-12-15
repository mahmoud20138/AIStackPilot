# AIStackPilot

**Plan and set up an AI workstation from Claude Code, Codex, OpenCode or Gemini CLI.** You can also use the local web dashboard, interactive terminal or CLI on Windows, macOS and Linux.

[Install the skill](#install-the-skill) · [See what gets added](#what-gets-added-to-my-pc) · [Choose a profile](#profiles-and-levels) · [Run without an agent](#run-without-an-agent)

## About

AIStackPilot is an [Agent Skill](SKILL.md) with a Python installer. Your agent reads the setup instructions, checks your machine and proposes tools for your work. You review the commands and choose what to install. **Only you can approve the workstation plan** by entering the phrase shown in your terminal or dashboard.

You can use it in two ways:

- **Already use an AI agent?** Add the skill to teach your agent the setup workflow. The skill appears under its original name, `ai-workstation-architect`. You don't need a separate marketplace plugin.
- **Setting up your first PC?** Open the [dashboard](#run-without-an-agent) and choose **Software engineering**. You can include Codex CLI, Claude Code, OpenCode or Gemini CLI in your plan, then add this skill to the clients you choose.

## Install the skill

You need Python 3.10+ and an agent with terminal access to the **target PC**. A cloud session can help plan a setup but can only modify the machine it can access.

### Choose your agent

With Git and Node.js 22.20+, review the third-party [Skills CLI](https://github.com/vercel-labs/skills) and run **one** command. Use `-g` for your user account or omit it for the current project.

| Agent | Install command | Built-in installer ID |
|---|---|---|
| Claude Code | `npx skills add mahmoud20138/AIStackPilot -g -a claude-code` | `claude` |
| OpenAI Codex | `npx skills add mahmoud20138/AIStackPilot -g -a codex` | `codex` |
| OpenCode | `npx skills add mahmoud20138/AIStackPilot -g -a opencode` | `opencode` |
| Gemini CLI | `npx skills add mahmoud20138/AIStackPilot -g -a gemini-cli` | `gemini` |
| Cursor | `npx skills add mahmoud20138/AIStackPilot -g -a cursor` | Use the Skills CLI |
| Other supported clients | `npx skills add mahmoud20138/AIStackPilot -g` | Choose interactively |

**Prefer Python only?** From the repository root, run `python scripts/aiwa.py install-skill claude`. Substitute the installer ID above. Review the destination and type `INSTALL SKILL` yourself. This copies `SKILL.md`, `README.md`, `scripts/` and `catalog/` into the client's user skill directory. It refuses to overwrite an existing copy.

For other compatible clients, place those four items together in a folder named `ai-workstation-architect` under the client's skill directory. If your agent cannot load skills, open the cloned repository and ask it to read [SKILL.md](SKILL.md) before planning.

### Try it in your agent

Restart or refresh the client and check that it discovers `ai-workstation-architect`. Try one of these prompts.

> Use ai-workstation-architect to scan this PC and prepare a Base software engineering plan. Keep my existing tools. Show me which commands would run and wait for my review.

> Use ai-workstation-architect for a Pro AI engineering and RAG setup. Include LangGraph and Qdrant. Explain what needs Docker and recommend a local model without downloading it.

> Use ai-workstation-architect for a Mid art and content creation setup. Include Blender, Krita and OBS. Exclude Docker and show me which apps need manual setup.

## What gets added to my PC?

Installing the skill adds instructions, scripts and catalog files. Installing the npm launcher adds the `aistackpilot` command. Neither step installs the tools in a workstation plan.

**Example from v0.1.1** · A default **Base / Software engineering** plan contains 20 entries before customization.

| Entries | What the plan includes | What happens after approval |
|---|---|---|
| 7 shared tools | Git, Node.js, uv, GitHub CLI, VS Code, Ollama, Docker | Detected executables are kept. Missing tools use a supported package manager or appear as manual steps. |
| 3 coding agents | Codex CLI, Claude Code, OpenCode | Missing clients use global npm installs with lifecycle scripts disabled. Vendor setup or login may still be needed. |
| 10 source repositories | Includes openai/codex, anomalyco/opencode and google-gemini/gemini-cli | Git clones the source. AIStackPilot does not build or run these projects. |

For example, the Gemini CLI **source** is in this Base plan. To install the **command**, select `gemini-cli` explicitly or choose Mid for this profile. Remove unwanted items before approving.

Other profiles can add the following actions.

| Selection | Effect on the PC |
|---|---|
| Python stacks | Creates separate virtual environments and installs binary wheels. [View every package](catalog/tools.json). |
| VS Code extensions | Installs selected extensions such as Python, Jupyter, Ruff or GitLens. Extensions can run when VS Code loads. |
| Docker images | Downloads Open WebUI, Qdrant or n8n images. Starting services and exposing ports are separate steps. |
| MCP, skills and providers | Exports configuration snippets, a portable copy of the skill or a provider guide. Registering remote MCP servers requires separate approval. |
| Local models | Shows hardware-based suggestions. Model downloads require an explicit selection. Ollama uses its own shared storage. |
| Manual items | Provides vendor instructions for items such as LM Studio, CUDA and ComfyUI Desktop. |

The installer stores its working files and journal under `~/.aiwa` by default. Set `AIWA_HOME` to change that location. System packages, global npm tools and editor extensions use their own installation locations. [Read the rollback limits](#cli-examples) before applying a large plan.

## Profiles and levels

Combine profiles to match your work. The [53 recipes](catalog/tools.json) and [500 candidate repositories](catalog/repositories.json) serve different purposes. The repository list is an unverified starting point. Popularity does not establish quality or safety.

| Level | Default plan limit | How entries are selected |
|---|---:|---|
| Base | 20 | First 10 matching recipes at most, then source projects |
| Mid | 50 | First 25 matching recipes at most, then source projects |
| Pro | 100 | All matching recipes first, then source projects |
| Pro Max | 200 | Same selection with more space for source projects |

Limits apply to the combined plan. A profile with fewer matches can produce a shorter list. Manual additions and optional models can increase the total. Each Python stack counts as one entry even when it contains several packages.

| Profile ID | Examples available across levels |
|---|---|
| `ai-engineering` | Transformers, LangChain, LangGraph, LlamaIndex, FastAPI |
| `rag-knowledge` | Qdrant client and Docker image, ChromaDB, Docling, PostgreSQL |
| `software-engineering` | Coding agents, VS Code extensions, Context7 |
| `art-design` | Blender, Krita, GIMP, Inkscape, ComfyUI Desktop (manual) |
| `content-creation` | OBS Studio, Audacity, FFmpeg, faster-whisper |
| `research-data` | JupyterLab, pandas, DuckDB, MLflow, Optuna |
| `automation-business` | n8n image, PostgreSQL, Playwright MCP configuration |
| `mcp-agents` | OpenAI Docs, Context7 and Playwright MCP configurations |
| `security-privacy` | Bandit, pip-audit, detect-secrets |
| `local-ai-beginners` | Ollama, Open WebUI image, LM Studio (manual) |
| `game-development` | Godot, Blender and game development source projects |

## Run without an agent

### npm launcher from GitHub

Requires Node.js 18+, Git and Python 3.10+. The launcher has no npm dependencies or automatic install scripts.

```sh
npm install -g --ignore-scripts github:mahmoud20138/AIStackPilot
aistackpilot web
```

Run `aistackpilot` without arguments to open the dashboard. All existing Python CLI commands are available, including `aistackpilot scan`, `aistackpilot tui`, `aistackpilot doctor` and `aistackpilot install-skill codex` (or `claude`, `opencode`, `gemini`). If PowerShell blocks npm's generated `.ps1` shim, use `npm.cmd` and `aistackpilot.cmd` instead. To remove the launcher, use `npm uninstall -g aistackpilot`; this does not remove tools previously approved and installed by AIStackPilot.

### Python dashboard

Download and extract the [source ZIP](https://github.com/mahmoud20138/AIStackPilot/archive/refs/heads/main.zip). Open a terminal in the extracted project folder. Windows PowerShell: `py -3 scripts/aiwa.py web`. Linux/macOS: `python3 scripts/aiwa.py web`. The browser opens a localhost-only dashboard. Select categories, level, individual tools and optional models. Review commands, then type the exact approval phrase yourself. Close the terminal when finished. If Python is missing, obtain it from https://www.python.org/downloads/ using the official installer and re-open the terminal. On Windows, ensure Python is on PATH. Do not run as administrator by default.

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

## Catalog discovery and platform support

- 500 distinct offline candidate repository names across 11 role groups; the list is an unverified seed, **not** a verified current worldwide top-500 ranking. `discover` uses GitHub's search API across 11 topics, excludes forks/archives, sorts by stars, and only replaces the live list when all queries succeed and at least 500 unique results exist. Partial results are saved separately. Metadata is not a security audit. No dynamic repository is executed automatically. Review last push, license, maintenance and alternatives before adopting.
- The separate recipe catalog includes native packages, isolated Python environments, coding CLIs, editor extensions, Docker image pulls, MCP/skill/provider exports and manual GUI installers. Some entries require the user to install a prerequisite or follow vendor instructions. Not all 500 repositories are applications. All source checkouts are scanned heuristically for selected risky installer patterns and remain source-only. All recipe versions and model tags are floating, unless vendor-managed. For production, pin and verify versions and package provenance before approving.
- Paid products are allowed as manual options but no subscription, purchases, or cloud calls are initiated by AIWA. Price, license and exact disk requirements may be unknown; check before approving. Windows uses Winget where available, macOS Homebrew, Debian-like Linux APT; other distributions and missing package managers require manual setup. No automatic sudo, GPU driver, CUDA or system Python replacement.

## Hardware, compatibility and credentials

RAM, disk, OS, CPU and NVIDIA VRAM are detected where possible; Apple unified memory is recognized. AMD/Intel GPU VRAM is not detected in this release. Model fit is estimated conservatively and checked again before apply; context length, quantization, runtime overhead, other workloads, disk and drivers still affect fit. Heavy Python/container recipes are blocked when RAM/disk are unknown or below a conservative minimum. There is no guarantee that every selected application will run. `doctor` reports runtime versions, basic version/dependency checks and unknowns; health score is the share of nonmanual actions with passed checks, not an inference benchmark or certification. Existing venvs are not overwritten. Native package managers can still change shared dependencies; review their own prompts. Python installs use binary wheels only in separate venvs; npm lifecycle scripts are disabled (some CLIs may require follow-up setup). Ollama uses its existing common store; installed tags are skipped; cross-runtime weight deduplication is not implemented.

Provider discovery checks presence of known environment keys without revealing values. Optional secure storage: install the `keyring` Python package yourself into the interpreter running AIWA, configure an approved OS credential backend (Windows Credential Locker, macOS Keychain, Secret Service or KWallet), then `python scripts/aiwa.py store-key OpenAI`. `run-agent OpenAI codex` injects the stored credential only into the explicitly approved client process environment; the client and its subprocesses can access it. Prefer vendor login where supported. Never paste keys into chat, manifests or the dashboard. Presence is not authentication. No provider API charges are triggered by discovery.

MCP configuration snippets are generated under exports. Remote registration with separate approval supports Codex, Claude Code and Gemini CLI; OpenCode receives an example for review, not automatic config edits. Local MCP servers must be inspected and activated separately. No generic support for every client or cloud-hosted agent. Skill-copy support targets common client locations and refuses overwrite; client versions may require other locations. Acceptance of packaged `.skill` files depends on the client.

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

## Maintainer releases

Run `npm run check:package` to test the packaged CLI offline. See the [release guide](docs/RELEASING.md) for first publication and automated releases.
