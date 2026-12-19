# AIStackPilot

**Set up an AI workstation with Claude Code, Codex, OpenCode or Gemini CLI.** Choose your work, preview the changes and approve the exact plan on your PC.

![Windows, macOS and Linux](https://img.shields.io/badge/Windows%20%C2%B7%20macOS%20%C2%B7%20Linux-2563eb) ![Python 3.10 or newer](https://img.shields.io/badge/Python-3.10%2B-0f766e) ![11 profiles](https://img.shields.io/badge/Profiles-11-7c3aed) ![102 recipes](https://img.shields.io/badge/Recipes-102-c2410c) ![1000 source candidates](https://img.shields.io/badge/Source%20candidates-1000-475569)

[Installation questions](#installation-questionnaire) · [Skill audit](#skill-and-package-parity-audit) · [Choose a mode](#choose-a-setup-mode) · [Autopilot](#autopilot-for-every-project) · [Installation checklist](#installation-checklist) · [First setup](#first-setup) · [Agent commands](#install-the-skill) · [11 categories](#choose-your-category) · [Levels](#profiles-and-levels) · [102 recipes](#tool-directory) · [1000 repositories](#repository-directory) · [Troubleshooting](#troubleshooting)

## Install

Choose one method. Both download the four-level installer from GitHub and require Python 3.10 or newer. The dashboard opens with Base selected. Review the plan before installing workstation tools.

### npm · Windows, macOS and Linux

Use Node.js 18+ and npm. The command installs the launcher globally. The remote download permission applies only to this npm command. Git is optional for installing the launcher.

```sh
npm install -g --ignore-scripts --prefer-online --allow-remote=root https://codeload.github.com/mahmoud20138/AIStackPilot/tar.gz/refs/heads/main
aistackpilot web
```

If your npm version warns about an unknown `--allow-remote` option, omit that flag on npm versions before 12. For global permission errors, use the curl method below on macOS or Linux. See [launcher troubleshooting](#npm-launcher-from-github) for PATH and PowerShell help.

### curl · macOS and Linux

Run this once in a terminal with curl, tar and Python 3. The installer stays in `~/AIStackPilot`. If that folder already exists, the first command stops the download to protect your files.

```sh
mkdir "$HOME/AIStackPilot" &&
curl -fsSL --retry 3 https://codeload.github.com/mahmoud20138/AIStackPilot/tar.gz/refs/heads/main -o "$HOME/AIStackPilot/source.tar.gz" &&
tar -xzf "$HOME/AIStackPilot/source.tar.gz" -C "$HOME/AIStackPilot" --strip-components=1 &&
sh "$HOME/AIStackPilot/launch.sh"
```

To reopen, run `sh "$HOME/AIStackPilot/launch.sh"` or `aistackpilot web` for npm. Keep the terminal open while using the dashboard.

## About

AIStackPilot is an [Agent Skill](SKILL.md) with a Python installer. Your agent reads the setup instructions, checks your machine and proposes tools for your work. You review the commands and choose what to install. **Only you can approve the workstation plan** by entering the phrase shown in your terminal or dashboard.

You can use it in two ways:

- **Already use an AI agent?** Add the skill to teach your agent the setup workflow. The skill appears under its original name, `ai-workstation-architect`. You don't need a separate marketplace plugin.
- **Setting up your first PC?** Open the [dashboard](#first-setup) and choose **Software engineering**. You can include Codex CLI, Claude Code, OpenCode or Gemini CLI in your plan, then add this skill to the clients you choose.

[Install with npm or curl](#install).

## Choose a setup mode

**Both choices take you to Autopilot project setup and review.** The starting mode determines who picks the initial tools. The installation level stays at Base unless you change it.

| Start here | Best fit | What you see next |
|---|---|---|
| 🟦 **Manual configuration** | You know the tool names, have an existing project, need specific dependencies or have little disk space. | An empty selection. Pick exactly what you want. Autopilot checks the selection without adding extra tools. |
| 🟩 **Autopilot** | You are starting a new project or need help choosing tools. | An editable shortlist for your profiles, level and detected hardware. Review and remove anything you do not want. |

```mermaid
flowchart TD
  scan[Check PC capabilities] --> manual[Manual configuration]
  scan --> auto[Autopilot]
  manual --> setup[Autopilot project setup]
  auto --> setup
  setup --> profile[Choose profiles and level]
  profile --> choices[Pick or edit tools and optional models]
  choices --> review[Autopilot checks the exact plan]
  review -->|Edit| choices
  review -->|Approve exact plan| install[Install and check results]
  review -->|Save or exit| stop[No installation]
  style manual fill:#1d4ed8,color:#fff
  style auto fill:#047857,color:#fff
  style review fill:#6d28d9,color:#fff
```

**PC guidance** · With less than 8 GiB RAM, less than 15 GiB free on the home drive, or either reading unknown, Autopilot leaves Python stacks, Docker images and source clones out of the starting list. It can still suggest native tools including Docker itself. You can edit the list. Unsupported heavy recipes remain manual. Meeting the thresholds does not guarantee enough space for the whole plan. Models are always opt-in.

**What Autopilot does here** · The local Python planner checks selected IDs, known executable prerequisites, model fit and supported installation methods. Review warnings about missing Git, npm, VS Code, Docker or Ollama. The planner does not use a cloud model, solve every dependency or silently approve changes.

**What happens after setup** · To keep Autopilot as your agent's lead for future tasks, include `autopilot-kit` in the approved plan. Manual starts empty, so add the kit explicitly. Autopilot suggests it by default. Without the kit you still get the same installation review.

[Start the dashboard](#first-setup) · [Use the terminal](#guided-terminal-and-cli) · [Check your installation](#verification) · [Recover or uninstall](#maintenance-and-rollback)

## Autopilot for every project

🟢 **Included in Base and higher levels** · The `autopilot-kit` recipe sets up one project folder. The default lead is a project edition of [Mahmoud's Autopilot v1.2.0](https://github.com/mahmoud20138/Autopilot/tree/df0a0ece331bf1fc8d85bdd42acb30fb86ed938c). It uses local instructions, approved tools and verification steps. No global client configuration, background session recording or marketplace auto-installation is required.

### Activate in three steps

1. In the dashboard, select **autopilot-kit** or keep it selected and set **Autopilot project folder** to an absolute path. The default is `~/AIStackPilot-project`. Use `--project PATH` with CLI `plan` or set `AIWA_PROJECT` for the terminal menu. Review the destination and approve the plan. Deselect the kit if you only want system tools.
2. Open that folder in **Codex or OpenCode** (`AGENTS.md`), **Claude Code** (`CLAUDE.md`) or **Gemini CLI** (`GEMINI.md`). Start a new session with project instructions enabled. All three files reference the same lead skill. Claude Code users can optionally expose namespaced commands with `claude --plugin-dir ./.aistackpilot`. Skip that option if you already load overlapping native plugins.
3. Try **“Plan only. Design a CSV import flow. Identify constraints, list the appropriate skills and propose acceptance tests. Do not edit files.”** Verify the agent uses preplanning and stays read-only. Next try **“Fix this failing test, explain the cause and show fresh test output.”** Expect debugging, a regression test and verification.

**Already have a workstation?** From the checkout, add only the project kit to a trusted folder. Replace `../my-project` with your path. The first command only writes a plan. Apply only if it succeeded and the displayed folder is correct.

```sh
python scripts/aiwa.py init-project ../my-project --out project-plan.json
python scripts/aiwa.py apply project-plan.json
python scripts/aiwa.py doctor
```

### What the lead selects

| Task | Specialist or integration | Expected result |
|---|---|---|
| 🧠 Resume a project | `project-memo` | Read relevant decisions from `.aistackpilot/local/MEMORY.md` and record concise, non-sensitive handoffs when authorized. |
| 🟣 Define a feature | `preplanning` → `planning-with-files` | Identify trade-offs, then use [Planning with Files](https://github.com/OthmanAdi/planning-with-files) templates for a single plan, findings and progress under `.aistackpilot/local/tasks/`. |
| 🔴 Fix a bug | `systematic-debugging` → `test-driven-development` | Establish the cause, reproduce it and verify the fix. |
| 🎨 Build a UI | `frontend-design` → `browser-check` | Apply [Anthropic's design skill](https://github.com/anthropics/skills/tree/main/skills/frontend-design) and exercise the UI with an available browser tool. |
| 🔵 Review code | `project-review` or `receiving-code-review` | Inspect the change or validate incoming feedback before editing. |
| 📚 Check an API | Approved Context7 or OpenAI Docs MCP | Consult relevant docs. [Configure MCP access](#mcp-skills-and-api-access) separately. |
| 🟢 Finish work | `verification-before-completion` | Run fresh checks and disclose anything untested. |

Four [Superpowers](https://github.com/obra/superpowers) Markdown skills cover debugging, test-driven development, review feedback and verification. The kit includes their supporting Markdown, without upstream hooks or executable helpers. Planning with Files uses a portable workflow with upstream templates. Autopilot adapts the upstream phase prompts to preserve human approval. Bundled revisions and licenses are in [starter.json](catalog/starter.json) and installed under `.aistackpilot/licenses/`.

**How automatic routing works** · The agent reads project instructions, chooses one implementation per phase and calls a matching available skill or follows its bundled Markdown directly. It can invoke already enabled plugins within their existing permissions. Each project needs its own setup. Hosts that ignore project instructions require you to explicitly ask them to read `.aistackpilot/skills/autopilot/SKILL.md`. There is no universal event listener.

**Conflicts and removal** · The installer skips the whole kit if it finds differing target files, a Codex override or a same-named skill in a checked project skill folder. For an existing project with custom rules, install into a fresh staging folder and manually merge the compatible instructions and resources after review. Global plugins and custom locations require client-side review. Identical files are reused. Rollback quarantines only unchanged files created by that run. Keep the local memory folder private, including when syncing a project.

### Project files, memory and conflicts

| Location relative to the selected project | Purpose |
|---|---|
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Entry points directing the agent to Autopilot on every task. |
| `.aistackpilot/skills/autopilot/SKILL.md` and `phases.md` | Lead instructions, routing table and phase prompts. Ten sibling skill directories provide the specialists. |
| `.aistackpilot/.claude-plugin/plugin.json` | Optional Claude Code plugin manifest. No background process starts during setup. |
| `.aistackpilot/local/MEMORY.md` | Local decisions and handoffs, written by the agent when authorized. |
| `.aistackpilot/local/tasks/TASK/` | Optional task-specific `task_plan.md`, `findings.md` and `progress.md`. |
| `.aistackpilot/.gitignore` | Ignores the local notes folder. Already tracked files remain tracked. |
| `.aistackpilot/licenses/` | License text and pinned source revisions for [Autopilot](https://github.com/mahmoud20138/Autopilot/tree/df0a0ece331bf1fc8d85bdd42acb30fb86ed938c), [Superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195), [Planning with Files](https://github.com/OthmanAdi/planning-with-files/tree/15109ceb006076635ef57e136848e822b07661b7) and [Anthropic Skills](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0). |

Use a dedicated project directory. A filesystem root, the home directory, `AGENTS.override.md`, a conflicting target file, a linked resource path or a same-named skill under `.agents/skills`, `.claude/skills`, `.opencode/skills` or `.gemini/skills` can block activation. Check the plan note. A manual kit in a larger plan does not block other items. Standalone `init-project` stops on conflict. Do not apply a leftover plan from a previous attempt.

## First setup

**New to AI?** Start with the dashboard. You can preview a plan without installing an agent, buying a subscription or providing an API key. Already have a coding assistant? [Add the skill](#install-the-skill) and use the example prompts below.

### 1. Open the dashboard

Install [Python 3.10 or newer](https://www.python.org/downloads/). Download the [source ZIP](https://github.com/mahmoud20138/AIStackPilot/archive/refs/heads/main.zip), extract it and open a terminal in the folder containing `SKILL.md` and `scripts`. Use your normal user account.

| System | Check Python | Start the dashboard | Native package manager |
|---|---|---|---|
| Windows PowerShell | `py -3 --version` | `py -3 scripts/aiwa.py web` | WinGet |
| macOS | `python3 --version` | `python3 scripts/aiwa.py web` | Homebrew |
| Linux | `python3 --version` | `python3 scripts/aiwa.py web` | APT on supported distributions |

Keep the terminal open. The dashboard runs on localhost. Missing package managers or unsupported recipes can require manual setup. Git is needed for source downloads. Agent CLIs installed through npm need both Node.js and npm available on your PATH.

### 2. Choose what you need

1. Check **Platform**, **Memory**, **GPU** and **Disk free**. Investigate missing or incorrect readings before choosing heavy workloads.
2. Select **Manual configuration** or **Autopilot**. Both open **Autopilot · Project setup**. Use **Change mode** to start over.
3. Pick one or more [profiles](#choose-your-category) and a level. For a first local model, select just **Local AI for beginners** and **Base**.
4. Click **Choose tools** for Manual or **Generate recommendations** for Autopilot. Use the category filter and switch between **All components**, **Selected only**, **Repositories** and **Tools & integrations**. Search names, packages and descriptions. Select or deselect individual rows or use **Select visible** / **Deselect visible** for the current filter. Filters alone do not change selection.
5. For a one-tool trial, clear the selection, switch to **All components**, search for `ollama` and select the native tool. Leave models empty. This trial excludes the project kit. Check **Selected only** before review.

Changing the mode, profile, level or catalog resets the component and model selection. Regenerating replaces edits. Changing the project folder invalidates the previous review. Check the folder again when switching modes.

### 3. Review and approve

Click **Review exact plan**. For the minimal example, expect one Ollama entry. If it is already installed, the plan should mark it as existing. Check costs, disk space, permissions and each command. Every action is a checked review row. Uncheck any row to remove it and regenerate the digest; expand rows to see commands and project file paths. Use **Save plan JSON** or **Save checklist TXT** for a local copy.

| Plan label | Meaning |
|---|---|
| 🟢 `existing` | Detected locally. The installer skips this item. |
| 🔵 `automatic` | Runs the listed commands after you approve. Some vendors may ask for additional confirmation. |
| 🟣 `configuration-only` | Writes files for review. No server is activated by the export. |
| 🟠 `source-only` | Clones Git source into the project storage directory. No build or setup script runs. |
| 🟡 `manual` | Read the reason and follow the vendor's instructions if appropriate. |

> [!IMPORTANT]
> To proceed, personally type the displayed `INSTALL` phrase including its 12-character plan code, then click **Approve & install**. To stop, close the dashboard without approving. A changed plan needs a fresh review. Never let an agent type the approval for you.

## Installation checklist

Manual begins empty; Autopilot selects a recommended subset based on profiles, level and initial hardware checks. Every recipe and source candidate can be browsed independently, and models are unchecked until explicitly selected. No installation occurs while selecting or reviewing.

1. Choose profiles and a tier. Select **My selected profiles + core**, a single category, or **All categories**.
2. Search for a tool or package. Check or uncheck each item. **Select visible** and **Deselect visible** apply only to filtered rows; **Clear all** clears component selection. Counts show selected, visible and total components.
3. Review the exact plan. Expand each checked item to inspect commands, the Python package list, project kit file paths or configuration export destination. Optional models are included in the review.
4. Uncheck unwanted actions in the review. A fresh plan and approval phrase are generated automatically. Save the checklist or plan JSON. Only approve the final selection.
5. After execution, use `doctor` and the run history to distinguish completed, skipped, failed and unverified components.

**CLI:** Save a plan, then export or display its checklist before approval.

```sh
python scripts/aiwa.py plan --mode autopilot --profiles ai-engineering rag-knowledge mcp-agents software-engineering --level pro-max --out workstation.json
python scripts/aiwa.py checklist workstation.json --out workstation-checklist.txt
python scripts/aiwa.py checklist workstation.json
python scripts/aiwa.py apply workstation.json
```

**TUI:** Each row is numbered and shows `[x]` if selected or `[ ]` if not selected. Manual accepts row numbers or full recipe/repository IDs. Autopilot accepts `+N` to add or `-N` to remove; a plain number removes. Separate entries by commas or spaces. Optional model tags are also multi-select.

**Checklist limits:** A checked entry means included in the proposed plan, not guaranteed installation or success. Grouped recipes show package lists and project files; their internal dependencies are not independently editable. Package managers may resolve additional transitive dependencies. Exact download sizes and compatibility of new recipes are not fully verified. Source-only projects are cloned, never executed. Manual entries are instructions rather than automatic installs. Selecting two alternatives does not make them compatible.

### Verify the result

Open **Execution and diagnostics** and select **Check workstation**. Use **Run history** to review individual results. For the Ollama example, open a fresh terminal and run `ollama --version` and `ollama list`. An empty list is expected before the first model download. If the service is unavailable, start Ollama first.

To try inference, return to the dashboard, choose one recommended model, review all selected items again and approve the new plan. Once the model appears in `ollama list`, run `ollama run MODEL_TAG` with that exact tag and ask a short question. Press Ctrl+C in the dashboard's terminal when finished.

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

## Installation questionnaire

This is the complete built-in setup flow for v0.2.0 on GitHub. Questions shown by third-party package managers, installers, client authentication and license dialogs can vary by platform and version. Those dialogs are separate from this questionnaire.

| Question or control | Available choices | Where and when |
|---|---|---|
| How would you like to start? | Manual configuration (empty selection); Autopilot (hardware-filtered shortlist). Both lead to Autopilot review. | Dashboard and TUI; CLI `--mode manual\|autopilot`. |
| Profiles | AI engineering, RAG and knowledge, software engineering, art and design, content creation, research and data, automation and business, MCP and agents, security and privacy, local AI for beginners, game development. Select one or more. | Dashboard and TUI; CLI `--profiles`. Defaults to AI engineering on the dashboard and CLI. |
| Installation level | Base (20), Mid (50), Pro (100), Pro Max (400). Base is the default. These are recommendation limits, including source-only entries; manual selections can exceed them. | Dashboard and TUI; CLI `--level`. |
| Repository catalog | Bundled 1000-name seed; saved complete GitHub ranking if available; attempt a fresh GitHub discovery. | Dashboard checkbox/refresh; CLI `discover` and `--live`. No catalog switch in the TUI. A complete live list does not establish safety, compatibility or global popularity. |
| Autopilot project folder | Default `~/AIStackPilot-project` (or `AIWA_PROJECT`); a dedicated absolute path in the dashboard; CLI `--project`. | Applies when `autopilot-kit` is selected. TUI has no separate path prompt; set the environment variable before opening it. |
| Exact tools | Any subset of the [102 tool recipes](#tool-directory) and [1000 bundled source entries](#repository-directory), or entries from the selected saved live catalog. | Dashboard checkboxes/search; Manual TUI accepts numbered rows or IDs. Autopilot TUI displays checked/unchecked items; +N adds, -N or plain N removes, blank keeps selection. CLI `--include`/`--exclude`. |
| Component view | My selected profiles + core; individual categories; All categories; All components; Selected only; Repositories; Tools & integrations; select/deselect visible; clear all. | Dashboard only. Search and filters affect display, not selection. |
| Optional models | None (default); eligible tags among `qwen2.5:0.5b`, `qwen2.5:3b`, `qwen2.5:7b`, `qwen2.5:14b`, `qwen2.5:32b`. | Dashboard supports multiple; TUI accepts multiple tags or blank; CLI repeat `--model`. Hardware and combined storage checks can reject a tag. |
| Online or offline | Online by default; `--offline` with a source bundle for repository actions. | CLI only. Offline plans do not automatically install missing OS packages, Python wheels, npm packages, images or model weights. |
| Approve the exact plan? | Type `INSTALL <12-character plan digest>` locally to approve. Edit individual checkboxes, save JSON or checklist TXT, or exit without approval. | Dashboard and interactive terminal. The plan owner types the phrase themselves. |

The terminal prompts, in order, are starting mode, profile numbers, level, row numbers or exact IDs (Manual) or +N/-N edits (Autopilot), optional model tags, then the exact installation phrase. The dashboard provides the catalog, project path and multi-model controls described above. The plain CLI uses flags and a separate interactive apply command. Neither the dashboard nor TUI currently asks for an exact disk budget, a cloud/local policy, a free/paid policy or a target-agent list.

### Additional decisions and conditional prompts

These actions are available after setup or when requested separately. They are not all required for a normal run.

| Decision | Choices and approval |
|---|---|
| Install the global/user workstation skill | Choose Codex, Claude Code, OpenCode or Gemini CLI using `install-skill`; type `INSTALL SKILL`. For other compatible clients use a reviewed manual copy or Skills CLI. |
| Activate a remote MCP | Choose Codex, Claude Code or Gemini CLI; choose `mcp-openai-docs` or `mcp-context7`. Type `ADD MCP aiwa-openai-docs` or `ADD MCP aiwa-context7`. Playwright is a configuration export, not an automatic registration. |
| Provider key | Choose one of the [15 providers](#mcp-skills-and-api-access); use vendor login, existing environment credentials or `store-key` with a supported OS keyring. Enter keys only in the local hidden prompt, or skip. |
| Launch a client with a stored key | Choose Codex, Claude, OpenCode or Gemini; choose a stored provider, then type `LAUNCH <agent>`. |
| Create offline source bundle | Choose plan and destination directory; type `BUNDLE <12-character plan digest>`. |
| Recover a run | Choose resume, repair, update, rollback or uninstall and run ID. Resume/repair/update create a new plan for separate approval. Rollback/uninstall prompt `ROLLBACK <run ID>`. Only managed files are quarantined. |
| Export/import a profile | Choose the plan/profile JSON and a destination file. Import reconstructs the plan on the target PC; review and apply separately. |

For vendor dialogs (such as license terms, authentication or elevation), choose whether to continue in the vendor's own interface. No permission is granted by choosing an installation level.

## Skill and package parity audit

The [install commands](#install) use the four-level version on GitHub. Registry releases may differ.

The npm package is named **aistackpilot**, but the [root skill](SKILL.md) declares `name: ai-workstation-architect`. The project kit has a different lead skill called `autopilot`, adapted from the author's GitHub Autopilot project, and a Claude plugin manifest named `aistackpilot`. Searching for the npm name as an Agent Skill may therefore not find the main setup skill. A future rename needs a migration plan for clients with the old name installed.

| Capability | Current implementation | Remaining work |
|---|---|---|
| Setup question parity | Skill instructs agents to ask about missing choices; dashboard/TUI have different controls. | Shared questionnaire schema with client, cost, local/cloud, storage budget and offline preferences enforced in the plan. |
| Project understanding | Role/level filters and manually selected project folder. | Inspect approved project manifests and determine required frameworks; avoid unused downloads. |
| Dependency intelligence | Detects several executables, isolates Python venvs and reports missing PATH prerequisites. | Resolve compatible Python, Node, CUDA/driver versions, dependency order and version constraints with pinned artifacts. |
| Repository catalog | 1000 distinct bundled names and optional metadata-based GitHub refresh. | Per-repo maintenance, license, security and actual setup verification; replace stale entries and deduplicate aliases. |
| Security | User-approved digest, no repository scripts run automatically, bounded scanner and npm lifecycle scripts disabled. | Pre-install source/signature and transitive dependency validation, risk levels and reviewed pinned versions. |
| Hardware and disk | RAM/disk scan, NVIDIA VRAM when available, Apple Silicon recognition and model budget checks. | AMD/Intel detection, actual free GPU memory, selected-drive capacity, aggregate download/working space and acceleration checks. |
| Models | Five Qwen 2.5 Ollama options, opt-in, existing tags reused. | More models/runtimes, permissioned download, model store shared where formats support it, checksum and inference verification. |
| Skills and orchestration | 11 local kit skills; instructions for Codex, Claude, OpenCode and Gemini; four Superpowers skills and Planning with Files templates. | Broad skill/plugin discovery with compatibility/duplicate resolution and verified native invocation in each client; optional full upstream plugin hooks only after separate review. |
| MCP | Three exports; two remote registrations in three clients. | Versioned universal registry, merge and duplicate detection by endpoint, authentication and operational tests. |
| API management | Presence detection for 15 provider environment variables; OS-keyring storage and selected client launch. | Authenticated provider/model discovery, custom endpoints and client-specific configuration with cost/policy controls. |
| Maintenance | Journal, replan to repair/resume/update, quarantine of owned files. | Transactional rollback of third-party installs, real version updates, system restore/snapshots and interrupted partial-directory recovery. |
| Portability/offline | Portable selection JSON and checksum-verified Git bundles; local skill kit can be installed offline. | Complete offline packages/wheels/images/model weights, reproducible dependency locks and native standalone installers. |
| Validation | Automated local tests, package smoke check, doctor with partial status checks. | Real third-party installation and end-to-end task routing on Windows, Linux and macOS; functional MCP/model checks. |

The audit distinguishes working planner functionality from future capabilities. Installing the project lead files is not proof that each agent has followed them. The 1000 candidates are not 1000 automatically installed applications; the 102 recipes include exports, manual steps and container pulls. Autopilot does not need a paid service just to generate a plan. Review actual runtime costs and licenses before approval.

## Choose your category

A **profile** is a professional category or genre. The middle column describes a project you might work on. The last column shows example tools available across levels. Click a category to see its source projects.

| Category | Choose it to… | Example tools |
|---|---|---|
| 🔵 [AI engineering](#ai-engineering) | Build model APIs and agent workflows | LangGraph + FastAPI |
| 🟣 [RAG and knowledge](#rag-knowledge) | Answer questions over documents with retrieval-augmented generation (RAG) | Docling + Qdrant |
| 🟢 [Software engineering](#software-engineering) | Code, test and review projects with an assistant | Codex CLI + VS Code |
| 🟠 [Art and design](#art-design) | Create illustrations, edit images and build 3D assets | Krita + Blender |
| 🔴 [Content creation](#content-creation) | Record tutorials, edit sound and transcribe video | OBS + FFmpeg |
| 🔵 [Research and data](#research-data) | Analyze tables, compare experiments and plot results | JupyterLab + pandas |
| 🟡 [Automation and business](#automation-business) | Connect apps and schedule repeatable workflows | n8n image + PostgreSQL |
| 🟣 [MCP and agents](#mcp-agents) | Connect assistants to tools through the Model Context Protocol (MCP) | Context7 + OpenAI Docs configurations |
| 🟢 [Security and privacy](#security-privacy) | Check your projects for exposed secrets and dependency issues | Bandit + pip-audit |
| 🔵 [Local AI for beginners](#local-ai-beginners) | Try private local inference on a personal computer | Ollama + Open WebUI image |
| 🟠 [Game development](#game-development) | Build games, simulations and 3D scenes | Godot + Blender |

**Combine categories** for a custom workstation. For a document assistant, combine AI engineering with RAG and knowledge. For illustrated video tutorials, combine Art and design with Content creation. To connect a coding assistant to documentation, combine Software engineering with MCP and agents.

## Profiles and levels

Combine profiles to match your work. The [102 recipes](catalog/tools.json) and [1000 candidate repositories](catalog/repositories.json) serve different purposes. The repository list is an unverified starting point. Popularity does not establish quality or safety.

| Level | Default plan limit | How entries are selected |
|---|---:|---|
| Base | 20 | First 11 matching recipes, missing MCP exports, then source projects |
| Mid | 50 | First 26 matching recipes, missing MCP exports, then source projects |
| Pro | 100 | All matching recipes and MCP exports first, then source projects |
| Pro Max | 400 | Twice the old 200-entry cap; combine categories for the broadest shortlist |

Limits apply to the combined plan. A profile with fewer matches can produce a shorter list. Manual additions and optional models can increase the total. Each Python stack counts as one entry even when it contains several packages.

### How many entries will I see?

These counts come from the bundled catalog before edits, live discovery or model selection. Each row represents a single profile. Combined profiles share common items, so their counts do not simply add up.

| Profile ID | 🟢 Base | 🔵 Mid | 🟣 Pro | 🟠 Pro Max | Source candidates |
|---|---:|---:|---:|---:|---:|
| `ai-engineering` | 20 | 50 | 100 | 154 | 118 |
| `rag-knowledge` | 20 | 50 | 100 | 127 | 103 |
| `software-engineering` | 20 | 50 | 100 | 147 | 107 |
| `art-design` | 20 | 50 | 100 | 118 | 91 |
| `content-creation` | 20 | 50 | 100 | 117 | 92 |
| `research-data` | 20 | 50 | 100 | 158 | 124 |
| `automation-business` | 20 | 50 | 100 | 126 | 101 |
| `mcp-agents` | 20 | 50 | 100 | 147 | 124 |
| `security-privacy` | 20 | 50 | 100 | 109 | 91 |
| `local-ai-beginners` | 20 | 50 | 100 | 109 | 89 |
| `game-development` | 20 | 50 | 100 | 110 | 85 |

Pro Max doubles the previous 200-entry ceiling to 400. A single category may have fewer than 400 matches; combine categories to reach the cap. All 1,102 catalog entries are browsable with manual selection, but bulk selection is not a recommendation to install everything. A level is not a storage budget.

## What gets added to my PC?

Installing the skill adds instructions, scripts and catalog files. Installing the npm launcher adds the `aistackpilot` command. Neither step installs the tools in a workstation plan.

**Example from v0.2.0** · A default **Base / Software engineering** plan contains 20 entries before customization.

| Entries | What the plan includes | What happens after approval |
|---|---|---|
| 7 shared tools | Git, Node.js, uv, GitHub CLI, VS Code, Ollama, Docker | Detected executables are kept. Missing tools use a supported package manager or appear as manual steps. |
| 3 coding agents | Codex CLI, Claude Code, OpenCode | Missing clients use global npm installs with lifecycle scripts disabled. Vendor setup or login may still be needed. |
| 1 Autopilot kit | 11 project skills and a Claude Code plugin manifest | Writes project instructions and local specialist files in the selected folder. |
| 3 MCP exports | OpenAI Docs, Context7 and Playwright | Writes examples only. Review access before activating a server. |
| 6 source repositories | Includes openai/codex, anomalyco/opencode and google-gemini/gemini-cli | Git clones the source. AIStackPilot does not build or run these projects. |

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

The installer stores its working files and journal under `~/.aiwa` by default. Set `AIWA_HOME` to change that location. System packages, global npm tools and editor extensions use their own installation locations. [Read the rollback limits](#maintenance-and-rollback) before applying a large plan.

## Tool directory

The [Autopilot kit](#autopilot-for-every-project) is the first recipe. Expand a group to see the exact [recipe IDs](catalog/tools.json). Use these names in the dashboard search or with `--include` and `--exclude`. A recipe describes an action. The [repository directory](#repository-directory) lists separate source downloads.

<details>
<summary><b>System tools and desktop apps</b> · 24</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `git` | core | WinGet `Git.Git` · Homebrew `git` · APT `git` |
| `node` | core | WinGet `OpenJS.NodeJS.LTS` · Homebrew `node` · APT `nodejs` |
| `uv` | core | WinGet `astral-sh.uv` · Homebrew `uv` |
| `github-cli` | core | WinGet `GitHub.cli` · Homebrew `gh` · APT `gh` |
| `vscode` | core, software-engineering | WinGet `Microsoft.VisualStudioCode` · Cask `visual-studio-code` |
| `ollama` | core, ai-engineering, local-ai-beginners | WinGet `Ollama.Ollama` · Homebrew `ollama` |
| `docker` | core, ai-engineering, automation-business | WinGet `Docker.DockerDesktop` · Cask `docker` |
| `ffmpeg` | content-creation, art-design | WinGet `Gyan.FFmpeg` · Homebrew `ffmpeg` · APT `ffmpeg` |
| `blender` | art-design, game-development | WinGet `BlenderFoundation.Blender` · Cask `blender` · APT `blender` |
| `krita` | art-design | WinGet `KDE.Krita` · Cask `krita` · APT `krita` |
| `obs` | content-creation | WinGet `OBSProject.OBSStudio` · Cask `obs` · APT `obs-studio` |
| `audacity` | content-creation | WinGet `Audacity.Audacity` · Cask `audacity` · APT `audacity` |
| `gimp` | art-design | WinGet `GIMP.GIMP.3` · Cask `gimp` · APT `gimp` |
| `inkscape` | art-design | WinGet `Inkscape.Inkscape` · Cask `inkscape` · APT `inkscape` |
| `godot` | game-development | WinGet `GodotEngine.GodotEngine` · Cask `godot` |
| `postgres` | rag-knowledge, research-data, automation-business | Homebrew `postgresql@16` · APT `postgresql-client` |
| `ripgrep` | software-engineering, mcp-agents | WinGet `BurntSushi.ripgrep.MSVC` · Homebrew `ripgrep` · APT `ripgrep` |
| `jq` | software-engineering, automation-business, research-data | WinGet `jqlang.jq` · Homebrew `jq` · APT `jq` |
| `cmake` | software-engineering, game-development | WinGet `Kitware.CMake` · Homebrew `cmake` · APT `cmake` |
| `ninja` | software-engineering, game-development | WinGet `Ninja-build.Ninja` · Homebrew `ninja` · APT `ninja-build` |
| `vlc` | content-creation | WinGet `VideoLAN.VLC` · Cask `vlc` · APT `vlc` |
| `kdenlive` | content-creation, art-design | WinGet `KDE.Kdenlive` · Cask `kdenlive` · APT `kdenlive` |
| `sqlite-cli` | rag-knowledge, research-data, automation-business | Homebrew `sqlite` · APT `sqlite3` |
| `pandoc` | research-data, content-creation | WinGet `JohnMacFarlane.Pandoc` · Homebrew `pandoc` · APT `pandoc` |

</details>

<details>
<summary><b>Coding agents installed globally with npm</b> · 4</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `codex-cli` | software-engineering, ai-engineering, core | `@openai/codex` |
| `claude-code` | software-engineering, ai-engineering | `@anthropic-ai/claude-code` |
| `opencode` | software-engineering, ai-engineering | `opencode-ai` |
| `gemini-cli` | software-engineering, ai-engineering | `@google/gemini-cli` |

</details>

<details>
<summary><b>Isolated Python environments and their packages</b> · 21</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `python-ai-stack` | ai-engineering, research-data | openai, anthropic, google-genai, litellm, huggingface-hub, transformers, sentence-transformers, langchain, langgraph, llama-index, fastapi, uvicorn, pydantic-ai, mcp, pytest |
| `data-stack` | research-data | numpy, pandas, polars, duckdb, scikit-learn, matplotlib, jupyterlab, streamlit, plotly |
| `rag-stack` | rag-knowledge, ai-engineering | qdrant-client, chromadb, pypdf, docling, rank-bm25, networkx |
| `audio-stack` | content-creation | faster-whisper, moviepy, soundfile, librosa |
| `defensive-security-stack` | security-privacy | bandit, pip-audit, detect-secrets |
| `huggingface-cli` | ai-engineering, research-data, local-ai-beginners | huggingface-hub |
| `ml-experiment-stack` | research-data, ai-engineering | mlflow, optuna, scikit-learn |
| `model-evaluation-stack` | ai-engineering, research-data | evaluate, rouge-score, bert-score |
| `agent-observability-stack` | ai-engineering, mcp-agents | opentelemetry-sdk, opentelemetry-api |
| `rag-evaluation-stack` | rag-knowledge, ai-engineering | ragas |
| `document-parsing-stack` | rag-knowledge, research-data | python-docx, openpyxl, beautifulsoup4, lxml |
| `code-quality-stack` | software-engineering | ruff, black, mypy, pre-commit, pytest-cov |
| `web-testing-stack` | software-engineering, automation-business | httpx, playwright |
| `image-processing-stack` | art-design, research-data | pillow, opencv-python, scikit-image |
| `subtitle-stack` | content-creation | srt, pysubs2, webvtt-py |
| `scientific-notebook-stack` | research-data | scipy, statsmodels, seaborn, sympy |
| `workflow-stack` | automation-business | prefect, sqlalchemy |
| `mcp-development-stack` | mcp-agents | mcp, pydantic, httpx |
| `privacy-analysis-stack` | security-privacy | presidio-analyzer, presidio-anonymizer |
| `local-inference-client-stack` | local-ai-beginners | ollama, gradio |
| `game-prototyping-stack` | game-development | pygame-ce |

</details>

<details>
<summary><b>VS Code extensions</b> · 14</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `vscode-python` | software-engineering, ai-engineering, research-data | `ms-python.python` |
| `vscode-jupyter` | research-data | `ms-toolsai.jupyter` |
| `vscode-continue` | software-engineering | `Continue.continue` |
| `vscode-ruff` | software-engineering, ai-engineering | `charliermarsh.ruff` |
| `vscode-copilot` | software-engineering | `GitHub.copilot` |
| `vscode-copilot-chat` | software-engineering | `GitHub.copilot-chat` |
| `vscode-docker` | software-engineering | `ms-azuretools.vscode-docker` |
| `vscode-gitlens` | software-engineering | `eamodio.gitlens` |
| `vscode-markdown` | software-engineering, research-data, content-creation | `yzhang.markdown-all-in-one` |
| `vscode-yaml` | software-engineering, automation-business | `redhat.vscode-yaml` |
| `vscode-editorconfig` | software-engineering | `EditorConfig.EditorConfig` |
| `vscode-cpp` | software-engineering, game-development | `ms-vscode.cpptools` |
| `vscode-godot` | game-development | `geequlim.godot-tools` |
| `vscode-rest-client` | software-engineering, ai-engineering | `humao.rest-client` |

</details>

<details>
<summary><b>Docker images to download</b> · 3</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `open-webui-container` | local-ai-beginners, ai-engineering | `ghcr.io/open-webui/open-webui:main` |
| `qdrant-container` | rag-knowledge, ai-engineering | `qdrant/qdrant:latest` |
| `n8n-container` | automation-business | `docker.n8n.io/n8nio/n8n:latest` |

</details>

<details>
<summary><b>MCP configuration exports</b> · 3</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `mcp-openai-docs` | mcp-agents, software-engineering, ai-engineering | https://developers.openai.com/mcp |
| `mcp-context7` | mcp-agents, software-engineering | https://mcp.context7.com/mcp |
| `mcp-playwright` | mcp-agents, software-engineering, automation-business | Review command: `npx @playwright/mcp@latest` |

</details>

<details>
<summary><b>API provider guide</b> · 1</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `provider-templates` | core, ai-engineering, local-ai-beginners | Provider environment variables, detection and local endpoints |

</details>

<details>
<summary><b>Portable Agent Skill</b> · 1</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `workstation-skill` | core, mcp-agents | Copy of the skill under the run’s exports folder |

</details>

<details>
<summary><b>Manual installations and vendor steps</b> · 30</summary>

| Recipe | Profiles | Package, destination or setup details |
|---|---|---|
| `lm-studio` | local-ai-beginners, ai-engineering | Official GUI installer; select OS and architecture, review license. [Vendor/source](https://lmstudio.ai/download) |
| `cuda` | ai-engineering, art-design | Only install when compatible NVIDIA GPU, driver and framework require it; never auto-change driver. [Vendor/source](https://developer.nvidia.com/cuda-downloads) |
| `comfyui-desktop` | art-design, content-creation | Choose a supported GPU/OS build, verify VRAM requirements and custom-node provenance. [Vendor/source](https://www.comfy.org/download) |
| `krita-ai-diffusion` | art-design | Review Krita plugin release and compatible inference backend; requires GPU or a remote server. [Vendor/source](https://github.com/Acly/krita-ai-diffusion) |
| `cursor-editor` | software-engineering | Official editor installer; optional paid plan and cloud processing. [Vendor/source](https://cursor.com/download) |
| `zotero` | research-data | Official reference manager; review optional storage subscription. [Vendor/source](https://www.zotero.org/download/) |
| `obsidian` | rag-knowledge, research-data | Official desktop knowledge manager; review community plugins individually. [Vendor/source](https://obsidian.md/download) |
| `mcp-filesystem` | mcp-agents, automation-business | Limit access to explicitly approved directories; inspect version and launch command before activation. [Vendor/source](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) |
| `drawio` | art-design, automation-business | Desktop diagram tool or web app; choose appropriate deployment. [Vendor/source](https://www.drawio.com/) |
| `mcp-inspector` | mcp-agents, ai-engineering | Developer diagnostic tool; review npm version and local access scope before starting. [Vendor/source](https://github.com/modelcontextprotocol/inspector) |
| `llama-cpp-runtime` | ai-engineering, local-ai-beginners | Choose CPU or compatible GPU build after checking architecture, driver and model memory; no automatic download. [Vendor/source](https://github.com/ggml-org/llama.cpp) |
| `pytorch-runtime` | ai-engineering, research-data | Select CPU, CUDA or ROCm wheels for the actual hardware and Python version; do not install incompatible runtime. [Vendor/source](https://pytorch.org/get-started/locally/) |
| `vllm-runtime` | ai-engineering | Check supported GPU, operating system, drivers and accelerator memory; use separate validated environment. [Vendor/source](https://github.com/vllm-project/vllm) |
| `jan-desktop` | local-ai-beginners | Choose supported desktop release; review model download and license separately. [Vendor/source](https://github.com/janhq/jan) |
| `ragflow` | rag-knowledge | Check platform, memory, Docker and storage requirements before deployment. [Vendor/source](https://github.com/infiniflow/ragflow) |
| `dify` | rag-knowledge, automation-business | Review multi-container deployment, credentials and exposed ports before configuring. [Vendor/source](https://github.com/langgenius/dify) |
| `label-studio` | research-data | Review server deployment and data storage; local access by default. [Vendor/source](https://github.com/HumanSignal/label-studio) |
| `openrefine` | research-data | Choose a supported release and review local data handling. [Vendor/source](https://github.com/OpenRefine/OpenRefine) |
| `davinci-resolve` | content-creation | Review GPU and OS requirements and free versus Studio licensing. [Vendor/source](https://www.blackmagicdesign.com/products/davinciresolve) |
| `freecad` | art-design, game-development | Download the appropriate release for CAD and 3D asset workflows. [Vendor/source](https://github.com/FreeCAD/FreeCAD) |
| `aseprite` | art-design, game-development | Review commercial binaries and source license; use approved vendor instructions. [Vendor/source](https://github.com/aseprite/aseprite) |
| `unity-editor` | game-development | Choose editor version, required SDKs and license; large downloads require explicit review. [Vendor/source](https://unity.com/download) |
| `unreal-engine` | game-development | Check GPU, disk, vendor account and licensing; not automated. [Vendor/source](https://www.unrealengine.com/download) |
| `superpowers-upstream` | software-engineering, mcp-agents | Optional original plugin. Starter kit already includes adapted planning and debugging workflows; avoid overlapping routing. [Vendor/source](https://github.com/obra/superpowers) |
| `planning-with-files-upstream` | software-engineering, mcp-agents | Optional upstream skill; starter kit already includes a planning-with-files specialist. Avoid duplicate activation. [Vendor/source](https://github.com/OthmanAdi/planning-with-files) |
| `gitleaks` | security-privacy, software-engineering | Select matching release and verify artifact checksums before scanning your own repositories. [Vendor/source](https://github.com/gitleaks/gitleaks) |
| `osv-scanner` | security-privacy, software-engineering | Review supported dependency manifests and release provenance before use. [Vendor/source](https://github.com/google/osv-scanner) |
| `semantic-kernel` | ai-engineering, mcp-agents | Choose SDK language and pinned dependencies separately; avoid redundant frameworks. [Vendor/source](https://github.com/microsoft/semantic-kernel) |
| `mcp-server-registry` | mcp-agents | Browse MCP server metadata; inspect each server and grant minimum permissions before activation. [Vendor/source](https://github.com/modelcontextprotocol/registry) |
| `flowise` | automation-business, rag-knowledge | Review local credentials, network binding and container/npm requirements before setup. [Vendor/source](https://github.com/FlowiseAI/Flowise) |

</details>

## npm launcher from GitHub

Use the [npm install command](#install) above. If the shell cannot find `aistackpilot`, run `npm prefix -g`. On macOS and Linux, add the `bin` subdirectory of that prefix to PATH. On Windows, add the prefix itself. Open a new terminal and check `aistackpilot --help`.

Run `aistackpilot` without arguments to open the dashboard. All existing Python CLI commands are available, including `aistackpilot scan`, `aistackpilot tui`, `aistackpilot doctor` and `aistackpilot install-skill codex` (or `claude`, `opencode`, `gemini`). If PowerShell blocks npm's generated `.ps1` shim, use `npm.cmd` and `aistackpilot.cmd` instead. To remove the launcher, use `npm uninstall -g aistackpilot`; this does not remove tools previously approved and installed by AIStackPilot.

## Guided terminal and CLI

Run `python scripts/aiwa.py tui` or `aistackpilot tui`. Enter `manual` or `autopilot`, then comma-separated profile numbers and a level. Press Enter for Base. Manual accepts numbered rows or IDs and owner/repository names. Autopilot shows checked and unchecked items; use +N to include or -N (or plain N) to remove. Leave the model prompt blank to skip downloads, or enter multiple eligible tags. Both paths display the exact plan before requesting approval.

To save a plan without installing, use one of the following commands from the checkout. Substitute `py -3` on Windows or `python3` on macOS and Linux if needed.

```sh
python scripts/aiwa.py plan --mode manual --profiles software-engineering --include git autopilot-kit --project ../demo --out manual.json
python scripts/aiwa.py plan --mode autopilot --profiles ai-engineering rag-knowledge --level base --project ../demo --out suggested.json
```

Manual uses only explicit IDs and optional model tags. Empty plans and unknown selections are rejected in guided mode. Autopilot merges explicit additions with suggestions. Exclusions win. Both write `start_mode` and `review_mode` into the plan. For compatibility, omitting `--mode` retains the original catalog selection, including source candidates on small PCs. Existing hardware checks still apply.

<details>
<summary>All 24 CLI commands and setup options</summary>

Run `python scripts/aiwa.py COMMAND --help` for accepted arguments. The npm wrapper forwards the same commands.

| Purpose | Commands |
|---|---|
| Open an interface | `web`, `tui` |
| Inspect this PC and catalog | `scan`, `catalog`, `discover`, `providers` |
| Prepare, install and verify | `plan`, `checklist`, `init-project`, `apply`, `doctor`, `history` |
| Transfer or work offline | `export-profile`, `import-profile`, `bundle` |
| Maintain a run | `resume`, `repair`, `update`, `rollback`, `uninstall` |
| Configure client access | `install-skill`, `add-mcp`, `store-key`, `run-agent` |

| Plan flag | Effect |
|---|---|
| `--mode manual` or `--mode autopilot` | Choose the starting selection. |
| `--profiles` and `--level` | Supply space-separated categories and one of `base`, `mid`, `pro`, `pro-max`. Defaults are `ai-engineering` and `base`. |
| `--include` and `--exclude` | Supply space-separated tool or repository IDs. |
| `--project` | Set the destination of the kit. Overrides `AIWA_PROJECT`. |
| `--model` | Repeat for multiple eligible tags. |
| `--live` | Use the saved discovery list when present. |
| `--offline` | Prepare an offline plan. Repository actions require `apply --bundle`. |
| `--out` | Save the plan, default `aiwa-plan.json`. Choose a fresh path to preserve old plans. |

</details>

## CLI examples

Run these from the project root. Replace `python` with `py -3` on Windows or `python3` on macOS and Linux. If you installed the npm launcher, replace `python scripts/aiwa.py` with `aistackpilot`.

### Scan and preview

```sh
python scripts/aiwa.py scan
python scripts/aiwa.py catalog
python scripts/aiwa.py plan --profiles software-engineering --level base --out plan.json
```

`scan` reports hardware and detected commands. `catalog` prints the local inventory. `plan` saves the proposed actions without applying them. Use a new output filename to keep earlier plans.

### Customize a plan

```sh
python scripts/aiwa.py plan --profiles ai-engineering rag-knowledge --level pro --include langchain-ai/langgraph --exclude cuda --out rag.json
python scripts/aiwa.py plan --profiles art-design content-creation --level mid --exclude docker --out creative.json
```

The first command adds a source checkout if absent. The second removes the Docker recipe. Exclusions do not automatically remove dependent items. Use the dashboard for an exact handpicked list.

**Optional model** · Only run this example if the dashboard recommends `qwen2.5:0.5b` for your machine. It adds a model to the entire Base selection. If you see “Selected model does not fit detected hardware”, omit `--model qwen2.5:0.5b` and check your available memory and storage.

```sh
python scripts/aiwa.py plan --profiles local-ai-beginners --level base --model qwen2.5:0.5b --out local.json
```

### Apply one saved plan

```sh
python scripts/aiwa.py apply plan.json
python scripts/aiwa.py doctor
python scripts/aiwa.py history
```

Replace `plan.json` with the file you reviewed. Approve in an interactive terminal. A failed item may be followed by successful actions, so check individual results. Keep the run ID from `history` for recovery. Plans and logs can contain local paths and hardware details. Review them before sharing.

[Return to guided setup](#guided-terminal-and-cli)

## Models and hardware

The following values come from the installer's Qwen 2.5 recommendation rules. They are estimates in GiB. The disk check also reserves 5 GiB across selected models.

| Ollama tag | Estimated model storage | VRAM for “GPU likely” | RAM for CPU or unified memory |
|---|---:|---:|---:|
| `qwen2.5:0.5b` | 2 | 1 | 4 |
| `qwen2.5:3b` | 5 | 3 | 8 |
| `qwen2.5:7b` | 9 | 6 | 16 |
| `qwen2.5:14b` | 15 | 11 | 24 |
| `qwen2.5:32b` | 30 | 23 | 48 |

The GPU path requires at least 4 GiB of RAM for the smallest model and 8 GiB for the others. The planner uses the largest detected NVIDIA GPU. It recognizes Apple Silicon unified memory and cannot measure AMD or Intel VRAM here. Python environment and container recipes switch to manual if detected RAM is below 8 GiB or free disk below 15 GiB, or either reading is unknown.

> [!WARNING]
> The scan reads total memory and free space on the home drive. Check the actual model drive, free memory, drivers and context size. The estimates cannot guarantee that inference will fit. Ollama reuses existing tags in its own store. Other runtimes may download separate copies.

## MCP, skills and API access

1. All profiles suggest the three MCP exports. Keep only the ones you need. Select `mcp-openai-docs`, `mcp-context7` or `mcp-playwright` and review the export plan. After approval, inspect the JSON under `~/.aiwa/exports/RUN_ID/`.
2. Check the service URL, permissions, data sent to the server and any charges. For a supported remote server, choose **one** example below. The command checks the client's current server list and asks for separate approval.
3. Run the client's own MCP list command, such as `codex mcp list`, and verify the server before using it. OpenCode receives a disabled configuration example. Local Playwright needs separate review and activation.

```sh
python scripts/aiwa.py add-mcp codex mcp-openai-docs
python scripts/aiwa.py add-mcp claude mcp-context7
python scripts/aiwa.py add-mcp gemini mcp-openai-docs
```

**Skills** · The `workstation-skill` recipe exports a portable copy. Use the [agent installation steps](#install-the-skill) to put it in a client. A repository containing other skills stays source-only until you review and configure those skills separately.

**Providers** · Run `python scripts/aiwa.py providers` to check for configured environment variables. It checks presence without showing values or validating accounts. The `provider-templates` recipe exports a guide with Ollama and LM Studio endpoint examples.

<details>
<summary>All 15 provider names and environment variables</summary>

| Provider | Environment variable |
|---|---|
| OpenAI | `OPENAI_API_KEY` |
| Anthropic | `ANTHROPIC_API_KEY` |
| Google Gemini | `GEMINI_API_KEY` |
| OpenRouter | `OPENROUTER_API_KEY` |
| Hugging Face | `HF_TOKEN` |
| Groq | `GROQ_API_KEY` |
| Mistral | `MISTRAL_API_KEY` |
| Together | `TOGETHER_API_KEY` |
| GitHub | `GH_TOKEN` |
| Azure OpenAI | `AZURE_OPENAI_API_KEY` |
| DeepSeek | `DEEPSEEK_API_KEY` |
| Cohere | `COHERE_API_KEY` |
| xAI | `XAI_API_KEY` |
| Fireworks | `FIREWORKS_API_KEY` |
| Tavily | `TAVILY_API_KEY` |

</details>

Prefer vendor login when available. For optional secure storage, install the Python `keyring` package in the interpreter running AIStackPilot and configure Windows Credential Locker, macOS Keychain, Secret Service or KWallet. Enter secrets only into the local secure prompt.

```sh
python scripts/aiwa.py store-key OpenAI
python scripts/aiwa.py run-agent OpenAI codex
```

The approved agent process and its subprocesses can access the injected key. Never paste credentials into chat, plans, Git or the dashboard. Cloud usage can incur charges.

### Storage and permissions

- `AIWA_HOME` defaults to `~/.aiwa`. It contains `state.json` (run history), `repos/`, `venvs/`, `exports/`, `quarantine/` and the downloaded `live-catalog.json`. `AIWA_PROJECT` controls the project folder independently.
- The built-in `install-skill` command creates an `ai-workstation-architect` subfolder under `~/.agents/skills` for Codex, `~/.claude/skills` for Claude, `~/.config/opencode/skills` for OpenCode or `~/.gemini/skills` for Gemini. It prompts before copying and refuses existing destinations.
- The provider export lists `http://127.0.0.1:11434` for Ollama and `http://127.0.0.1:1234/v1` for LM Studio. Check the running service and port yourself. Keys saved by `store-key` use the OS keyring service `AIWA`. Manage removal in your credential manager. `providers` checks the environment only.
- Live discovery contacts GitHub and can use `GH_TOKEN` or `GITHUB_TOKEN`. Package installation, Git cloning and approved model downloads contact their respective providers. Review third-party terms, pricing, network access and privileges. No purchases or subscriptions are included.

## Maintenance and rollback

Run `python scripts/aiwa.py history` and substitute the actual run ID for `RUN_ID`. Pick the operation you need.

| Goal | Command | What happens |
|---|---|---|
| Continue an interrupted run | `python scripts/aiwa.py resume RUN_ID --out resume.json` | Replans pending, missing and failed actions. |
| Retry after fixing prerequisites | `python scripts/aiwa.py repair RUN_ID --out repair.json` | Uses the same retry logic. Manual items need separate work. |
| Refresh the original choices | `python scripts/aiwa.py update RUN_ID --out update.json` | Replans with current recipes. Existing packages are skipped. |
| Undo owned changes | `python scripts/aiwa.py rollback RUN_ID` | Lists owned paths and asks you to confirm quarantine. |
| Remove a run's managed files | `python scripts/aiwa.py uninstall RUN_ID` | Uses the same quarantine operation. |

Review a new JSON plan and use `apply` on that file. Back up your edits before rollback. Managed source, environments and exports move to `~/.aiwa/quarantine/RUN_ID/`. Global npm packages, system tools, editor extensions, images, models and client registrations remain. Use the vendor's removal steps for those. The journal cannot restore an entire computer.

### Transfer a profile

On the first PC, run `python scripts/aiwa.py export-profile plan.json portable.json`. Transfer the profile to the second PC with the same installer. Run `python scripts/aiwa.py import-profile portable.json --out target.json` there. Check missing IDs, hardware and model fit before approving. The profile carries selections without credentials, approval, project path, setup mode or pinned versions. Set `AIWA_PROJECT` on the target before importing if needed. Review the destination again.

### Offline source bundles

1. On an online PC, generate and review a Base plan with the command below. Run the bundle command and approve the source download. Full Git histories can be large.

```sh
python scripts/aiwa.py plan --profiles software-engineering --level base --out online.json
python scripts/aiwa.py bundle online.json ./bundle
```

2. Transfer the installer and bundle folder. Verify the manifest through a trusted channel. The target needs Python and Git.
3. On the offline PC, use the same catalog and source selection. Review the new plan and apply it with the bundle.

```sh
python scripts/aiwa.py plan --profiles software-engineering --level base --offline --out offline.json
python scripts/aiwa.py apply offline.json --bundle ./bundle
```

SHA-256 checks source files against the manifest. Package installers, wheels, npm dependencies, model weights and Docker images need their own offline provisioning.

## Troubleshooting

| Symptom | Next step |
|---|---|
| PowerShell blocks a script | Use `npm.cmd`, `npx.cmd` or `aistackpilot.cmd`. The Python launcher also works directly. |
| Agent cannot find the skill | Restart the client, look for `ai-workstation-architect` and check the selected user or project scope. Back up an existing copy before replacing it. |
| Tool shows as manual | Read the plan note. Check the OS package manager, RAM and storage. Do not force elevation or change drivers automatically. |
| npm client fails after installation | Check `node --version` and `npm --version` in a fresh terminal. Lifecycle scripts are disabled. Review the vendor setup instructions. |
| Interrupted task or stale lock | Verify that no install is running before moving a stale `~/.aiwa/install.lock` directory. Inspect partial files before retrying. Existing directories are skipped. |
| Low or missing health score | Inspect `doctor` results for the latest run. Passed checks earn credit, unverified entries do not, and manual items are excluded. No conclusive checks means no score. Test the actual workflow yourself. |

## Repository directory

Browse the 1000 distinct names from [repositories.json](catalog/repositories.json). Some names are shared by several categories, producing 1125 category memberships. The curated seed list was expanded using public GitHub topic-search results. This is discovery, not installation or security approval. Expand a category and click an owner/project link to inspect the source. Use the full name in dashboard search. The star counts, availability, licenses and maintenance of these seed entries have not been verified. Some links may have moved or been misclassified.

**Refresh the ranking** · Click **Refresh live catalog**, then choose **Use downloaded GitHub ranking** and regenerate recommendations. In the CLI, run the following commands.

```sh
python scripts/aiwa.py discover
python scripts/aiwa.py plan --profiles ai-engineering --level pro --live --out live.json
```

Discovery queries two pages each for 11 GitHub topics, filters forks and archives, and sorts candidates by stars. A complete refresh needs all queries to succeed and at least 1,000 unique results. Partial results stay separate. Without a saved live list, `--live` falls back to the bundled catalog. The lists below always describe the bundled version.

> [!CAUTION]
> Each approved checkout goes under `~/.aiwa/repos/OWNER/PROJECT`. A heuristic scan flags selected script patterns after cloning. Review the repository, dependencies, license and exact revision before running any code. Recipe versions and model tags can change.

### ai-engineering

🔵 **AI engineering** · Run local models with [`ollama/ollama`](https://github.com/ollama/ollama).

<details>
<summary>Browse 118 source repositories</summary>

- [ollama/ollama](https://github.com/ollama/ollama)
- [open-webui/open-webui](https://github.com/open-webui/open-webui)
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)
- [vllm-project/vllm](https://github.com/vllm-project/vllm)
- [milvus-io/milvus](https://github.com/milvus-io/milvus)
- [langgenius/dify](https://github.com/langgenius/dify)
- [sgl-project/sglang](https://github.com/sgl-project/sglang)
- [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)
- [huggingface/transformers](https://github.com/huggingface/transformers)
- [huggingface/accelerate](https://github.com/huggingface/accelerate)
- [huggingface/peft](https://github.com/huggingface/peft)
- [huggingface/trl](https://github.com/huggingface/trl)
- [upstash/context7](https://github.com/upstash/context7)
- [pytorch/pytorch](https://github.com/pytorch/pytorch)
- [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern)
- [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow)
- [keras-team/keras](https://github.com/keras-team/keras)
- [langchain-ai/langchain](https://github.com/langchain-ai/langchain)
- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)
- [run-llama/llama_index](https://github.com/run-llama/llama_index)
- [microsoft/autogen](https://github.com/microsoft/autogen)
- [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)
- [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)
- [microsoft/graphrag](https://github.com/microsoft/graphrag)
- [openai/openai-agents-python](https://github.com/openai/openai-agents-python)
- [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)
- [anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- [browser-use/browser-use](https://github.com/browser-use/browser-use)
- [openai/openai-python](https://github.com/openai/openai-python)
- [BerriAI/litellm](https://github.com/BerriAI/litellm)
- [ollama/ollama-python](https://github.com/ollama/ollama-python)
- [huggingface/text-generation-inference](https://github.com/huggingface/text-generation-inference)
- [ScrapeGraphAI/Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai)
- [ml-explore/mlx](https://github.com/ml-explore/mlx)
- [mem0ai/mem0](https://github.com/mem0ai/mem0)
- [ComposioHQ/composio](https://github.com/ComposioHQ/composio)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [mistralai/mistral-inference](https://github.com/mistralai/mistral-inference)
- [deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)
- [QwenLM/Qwen3](https://github.com/QwenLM/Qwen3)
- [unslothai/unsloth](https://github.com/unslothai/unsloth)
- [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl)
- [Lightning-AI/pytorch-lightning](https://github.com/Lightning-AI/pytorch-lightning)
- [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed)
- [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)
- [NVIDIA/NeMo](https://github.com/NVIDIA/NeMo)
- [microsoft/onnxruntime](https://github.com/microsoft/onnxruntime)
- [onnx/onnx](https://github.com/onnx/onnx)
- [apache/tvm](https://github.com/apache/tvm)
- [ray-project/ray](https://github.com/ray-project/ray)
- [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- [modal-labs/modal-client](https://github.com/modal-labs/modal-client)
- [bentoml/BentoML](https://github.com/bentoml/BentoML)
- [mlabonne/llm-course](https://github.com/mlabonne/llm-course)
- [openllmetry/openllmetry](https://github.com/openllmetry/openllmetry)
- [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)
- [langfuse/langfuse](https://github.com/langfuse/langfuse)
- [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix)
- [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)
- [confident-ai/deepeval](https://github.com/confident-ai/deepeval)
- [explodinggradients/ragas](https://github.com/explodinggradients/ragas)
- [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)
- [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel)
- [google/adk-python](https://github.com/google/adk-python)
- [googleapis/python-genai](https://github.com/googleapis/python-genai)
- [openai/tiktoken](https://github.com/openai/tiktoken)
- [huggingface/tokenizers](https://github.com/huggingface/tokenizers)
- [sentence-transformers/sentence-transformers](https://github.com/sentence-transformers/sentence-transformers)
- [FlagOpen/FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding)
- [AnswerDotAI/ModernBERT](https://github.com/AnswerDotAI/ModernBERT)
- [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)
- [huggingface/smolagents](https://github.com/huggingface/smolagents)
- [lm-sys/FastChat](https://github.com/lm-sys/FastChat)
- [internlm/lmdeploy](https://github.com/internlm/lmdeploy)
- [InternLM/InternLM](https://github.com/InternLM/InternLM)
- [huggingface/candle](https://github.com/huggingface/candle)
- [turboderp/exllamav2](https://github.com/turboderp/exllamav2)
- [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm)
- [intel/neural-compressor](https://github.com/intel/neural-compressor)
- [microsoft/Olive](https://github.com/microsoft/Olive)
- [affaan-m/ECC](https://github.com/affaan-m/ECC)
- [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)
- [f/prompts.chat](https://github.com/f/prompts.chat)
- [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)
- [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)
- [paperclipai/paperclip](https://github.com/paperclipai/paperclip)
- [tt-a1i/archify](https://github.com/tt-a1i/archify)
- [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model)
- [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)
- [rtk-ai/rtk](https://github.com/rtk-ai/rtk)
- [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)
- [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai)
- [bytedance/deer-flow](https://github.com/bytedance/deer-flow)
- [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch)
- [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom)
- [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)
- [blader/humanizer](https://github.com/blader/humanizer)
- [ZhuLinsen/daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)
- [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory)
- [asgeirtj/system_prompts_leaks](https://github.com/asgeirtj/system_prompts_leaks)
- [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT)
- [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar)
- [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book)
- [MemPalace/mempalace](https://github.com/MemPalace/mempalace)
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)
- [pathwaycom/serviette](https://github.com/pathwaycom/serviette)
- [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio)
- [mudler/LocalAI](https://github.com/mudler/LocalAI)
- [yetone/magpie](https://github.com/yetone/magpie)
- [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot)
- [AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot)

</details>

### rag-knowledge

🟣 **RAG and knowledge** · Explore graph-based retrieval with [`microsoft/graphrag`](https://github.com/microsoft/graphrag).

<details>
<summary>Browse 103 source repositories</summary>

- [qdrant/qdrant](https://github.com/qdrant/qdrant)
- [open-webui/open-webui](https://github.com/open-webui/open-webui)
- [chroma-core/chroma](https://github.com/chroma-core/chroma)
- [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)
- [milvus-io/milvus](https://github.com/milvus-io/milvus)
- [weaviate/weaviate](https://github.com/weaviate/weaviate)
- [pgvector/pgvector](https://github.com/pgvector/pgvector)
- [lancedb/lancedb](https://github.com/lancedb/lancedb)
- [facebookresearch/faiss](https://github.com/facebookresearch/faiss)
- [apache/lucene](https://github.com/apache/lucene)
- [elastic/elasticsearch](https://github.com/elastic/elasticsearch)
- [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch)
- [typesense/typesense](https://github.com/typesense/typesense)
- [langchain-ai/langchain](https://github.com/langchain-ai/langchain)
- [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch)
- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)
- [neo4j/neo4j](https://github.com/neo4j/neo4j)
- [run-llama/llama_index](https://github.com/run-llama/llama_index)
- [kuzu/kuzu](https://github.com/kuzu/kuzu)
- [networkx/networkx](https://github.com/networkx/networkx)
- [graphology/graphology](https://github.com/graphology/graphology)
- [microsoft/graphrag](https://github.com/microsoft/graphrag)
- [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)
- [HKUDS/RAG-Anything](https://github.com/HKUDS/RAG-Anything)
- [infiniflow/ragflow](https://github.com/infiniflow/ragflow)
- [deepset-ai/haystack](https://github.com/deepset-ai/haystack)
- [neuml/txtai](https://github.com/neuml/txtai)
- [zilliztech/GPTCache](https://github.com/zilliztech/GPTCache)
- [ScrapeGraphAI/Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai)
- [mem0ai/mem0](https://github.com/mem0ai/mem0)
- [getzep/graphiti](https://github.com/getzep/graphiti)
- [getzep/zep](https://github.com/getzep/zep)
- [letta-ai/letta](https://github.com/letta-ai/letta)
- [unstructured-io/unstructured](https://github.com/unstructured-io/unstructured)
- [docling-project/docling](https://github.com/docling-project/docling)
- [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)
- [opendatalab/MinerU](https://github.com/opendatalab/MinerU)
- [VikParuchuri/marker](https://github.com/VikParuchuri/marker)
- [pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF)
- [py-pdf/pypdf](https://github.com/py-pdf/pypdf)
- [jsvine/pdfplumber](https://github.com/jsvine/pdfplumber)
- [apache/tika](https://github.com/apache/tika)
- [Tesseract-OCR/tesseract](https://github.com/Tesseract-OCR/tesseract)
- [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- [mindee/doctr](https://github.com/mindee/doctr)
- [benbusby/whoogle-search](https://github.com/benbusby/whoogle-search)
- [searxng/searxng](https://github.com/searxng/searxng)
- [jina-ai/jina](https://github.com/jina-ai/jina)
- [jina-ai/reader](https://github.com/jina-ai/reader)
- [LLMWare-ai/llmware](https://github.com/LLMWare-ai/llmware)
- [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)
- [pathwaycom/pathway](https://github.com/pathwaycom/pathway)
- [microsoft/presidio](https://github.com/microsoft/presidio)
- [databrickslabs/dolly](https://github.com/databrickslabs/dolly)
- [instructlab/instructlab](https://github.com/instructlab/instructlab)
- [spotify/annoy](https://github.com/spotify/annoy)
- [redis/redis](https://github.com/redis/redis)
- [apache/age](https://github.com/apache/age)
- [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)
- [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor)
- [patchy631/ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub)
- [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques)
- [opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf)
- [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- [simstudioai/sim](https://github.com/simstudioai/sim)
- [labring/FastGPT](https://github.com/labring/FastGPT)
- [humanlayer/12-factor-agents](https://github.com/humanlayer/12-factor-agents)
- [xerj-org/xerj](https://github.com/xerj-org/xerj)
- [Cinnamon/kotaemon](https://github.com/Cinnamon/kotaemon)
- [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents)
- [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- [AccumulateMore/CV](https://github.com/AccumulateMore/CV)
- [1Panel-dev/MaxKB](https://github.com/1Panel-dev/MaxKB)
- [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)
- [liyupi/ai-guide](https://github.com/liyupi/ai-guide)
- [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai)
- [dipakkr/awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)
- [NirDiamant/agents-towards-production](https://github.com/NirDiamant/agents-towards-production)
- [coze-dev/coze-studio](https://github.com/coze-dev/coze-studio)
- [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom)
- [eosphoros-ai/DB-GPT](https://github.com/eosphoros-ai/DB-GPT)
- [elizaOS/eliza](https://github.com/elizaOS/eliza)
- [rocketride-org/rocketride-server](https://github.com/rocketride-org/rocketride-server)
- [MemoriLabs/Memori](https://github.com/MemoriLabs/Memori)
- [Canner/WrenAI](https://github.com/Canner/WrenAI)
- [arc53/DocsGPT](https://github.com/arc53/DocsGPT)
- [RyanCodrai/turbovec](https://github.com/RyanCodrai/turbovec)
- [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense)
- [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book)
- [memvid/memvid](https://github.com/memvid/memvid)
- [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills)
- [alibaba/zvec](https://github.com/alibaba/zvec)
- [pathwaycom/serviette](https://github.com/pathwaycom/serviette)
- [ConardLi/easy-dataset](https://github.com/ConardLi/easy-dataset)
- [datawhalechina/llm-universe](https://github.com/datawhalechina/llm-universe)
- [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio)
- [EverMind-AI/EverOS](https://github.com/EverMind-AI/EverOS)
- [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN)
- [datawhalechina/all-in-rag](https://github.com/datawhalechina/all-in-rag)
- [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot)
- [langchain4j/langchain4j](https://github.com/langchain4j/langchain4j)
- [codexu/note-gen](https://github.com/codexu/note-gen)

</details>

### software-engineering

🟢 **Software engineering** · Inspect the coding agent source with [`openai/codex`](https://github.com/openai/codex).

<details>
<summary>Browse 107 source repositories</summary>

- [openai/codex](https://github.com/openai/codex)
- [anomalyco/opencode](https://github.com/anomalyco/opencode)
- [anthropics/claude-code](https://github.com/anthropics/claude-code)
- [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)
- [aider-ai/aider](https://github.com/aider-ai/aider)
- [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)
- [cline/cline](https://github.com/cline/cline)
- [RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)
- [continuedev/continue](https://github.com/continuedev/continue)
- [TabbyML/tabby](https://github.com/TabbyML/tabby)
- [sourcegraph/cody](https://github.com/sourcegraph/cody)
- [plandex-ai/plandex](https://github.com/plandex-ai/plandex)
- [block/goose](https://github.com/block/goose)
- [charmbracelet/crush](https://github.com/charmbracelet/crush)
- [microsoft/vscode](https://github.com/microsoft/vscode)
- [microsoft/monaco-editor](https://github.com/microsoft/monaco-editor)
- [neovim/neovim](https://github.com/neovim/neovim)
- [helix-editor/helix](https://github.com/helix-editor/helix)
- [Zed-industries/zed](https://github.com/Zed-industries/zed)
- [jetify-com/devbox](https://github.com/jetify-com/devbox)
- [astral-sh/uv](https://github.com/astral-sh/uv)
- [astral-sh/ruff](https://github.com/astral-sh/ruff)
- [psf/black](https://github.com/psf/black)
- [pytest-dev/pytest](https://github.com/pytest-dev/pytest)
- [pypa/pip](https://github.com/pypa/pip)
- [pypa/pipx](https://github.com/pypa/pipx)
- [pypa/hatch](https://github.com/pypa/hatch)
- [python-poetry/poetry](https://github.com/python-poetry/poetry)
- [pre-commit/pre-commit](https://github.com/pre-commit/pre-commit)
- [jqlang/jq](https://github.com/jqlang/jq)
- [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep)
- [sharkdp/fd](https://github.com/sharkdp/fd)
- [junegunn/fzf](https://github.com/junegunn/fzf)
- [sharkdp/bat](https://github.com/sharkdp/bat)
- [cli/cli](https://github.com/cli/cli)
- [GitTools/GitVersion](https://github.com/GitTools/GitVersion)
- [git/git](https://github.com/git/git)
- [git-lfs/git-lfs](https://github.com/git-lfs/git-lfs)
- [docker/compose](https://github.com/docker/compose)
- [moby/moby](https://github.com/moby/moby)
- [podman-desktop/podman-desktop](https://github.com/podman-desktop/podman-desktop)
- [containers/podman](https://github.com/containers/podman)
- [hashicorp/terraform](https://github.com/hashicorp/terraform)
- [opentofu/opentofu](https://github.com/opentofu/opentofu)
- [ansible/ansible](https://github.com/ansible/ansible)
- [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
- [helm/helm](https://github.com/helm/helm)
- [fastapi/fastapi](https://github.com/fastapi/fastapi)
- [encode/uvicorn](https://github.com/encode/uvicorn)
- [pydantic/pydantic](https://github.com/pydantic/pydantic)
- [pallets/flask](https://github.com/pallets/flask)
- [django/django](https://github.com/django/django)
- [tiangolo/full-stack-fastapi-template](https://github.com/tiangolo/full-stack-fastapi-template)
- [nodejs/node](https://github.com/nodejs/node)
- [pnpm/pnpm](https://github.com/pnpm/pnpm)
- [denoland/deno](https://github.com/denoland/deno)
- [oven-sh/bun](https://github.com/oven-sh/bun)
- [vitejs/vite](https://github.com/vitejs/vite)
- [vercel/next.js](https://github.com/vercel/next.js)
- [facebook/react](https://github.com/facebook/react)
- [sveltejs/svelte](https://github.com/sveltejs/svelte)
- [vuejs/core](https://github.com/vuejs/core)
- [microsoft/playwright](https://github.com/microsoft/playwright)
- [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer)
- [vitest-dev/vitest](https://github.com/vitest-dev/vitest)
- [jestjs/jest](https://github.com/jestjs/jest)
- [SeleniumHQ/selenium](https://github.com/SeleniumHQ/selenium)
- [locustio/locust](https://github.com/locustio/locust)
- [grafana/k6](https://github.com/grafana/k6)
- [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)
- [medusajs/medusa](https://github.com/medusajs/medusa)
- [oraios/serena](https://github.com/oraios/serena)
- [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)
- [Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)
- [ParadevAI/Paradev](https://github.com/ParadevAI/Paradev)
- [OrchestratorInc/agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)
- [getagentseal/codeburn](https://github.com/getagentseal/codeburn)
- [cobusgreyling/loop-engineering](https://github.com/cobusgreyling/loop-engineering)
- [superplanehq/superplane](https://github.com/superplanehq/superplane)
- [Gentleman-Programming/gentle-ai](https://github.com/Gentleman-Programming/gentle-ai)
- [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer)
- [mvschwarz/openrig](https://github.com/mvschwarz/openrig)
- [jnMetaCode/superpowers-zh](https://github.com/jnMetaCode/superpowers-zh)
- [rtk-ai/rtk](https://github.com/rtk-ai/rtk)
- [JetBrains/thinkrail](https://github.com/JetBrains/thinkrail)
- [automazeio/ccpm](https://github.com/automazeio/ccpm)
- [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan)
- [FlorianBruniaux/claude-code-ultimate-guide](https://github.com/FlorianBruniaux/claude-code-ultimate-guide)
- [xirong/my-git](https://github.com/xirong/my-git)
- [Tencent/LoopForge](https://github.com/Tencent/LoopForge)
- [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame)
- [tw93/Kaku](https://github.com/tw93/Kaku)
- [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- [chaitin/MonkeyAI](https://github.com/chaitin/MonkeyAI)
- [agent-of-empires/agent-of-empires](https://github.com/agent-of-empires/agent-of-empires)
- [metalbear-co/mirrord](https://github.com/metalbear-co/mirrord)
- [openBitFun/OpenBitFun](https://github.com/openBitFun/OpenBitFun)
- [zhukunpenglinyutong/desktop-cc-gui](https://github.com/zhukunpenglinyutong/desktop-cc-gui)
- [lennney/stop-that-shit](https://github.com/lennney/stop-that-shit)
- [flypythoncom/python](https://github.com/flypythoncom/python)
- [BytePioneer-AI/codex-host](https://github.com/BytePioneer-AI/codex-host)
- [anymorph-ai/morph-code](https://github.com/anymorph-ai/morph-code)
- [yvgude/lean-ctx](https://github.com/yvgude/lean-ctx)
- [ilysenko/codex-desktop-linux](https://github.com/ilysenko/codex-desktop-linux)
- [SeemSeam/claude_codex_bridge](https://github.com/SeemSeam/claude_codex_bridge)
- [Gentleman-Programming/gentle-shell](https://github.com/Gentleman-Programming/gentle-shell)
- [QwenAudio/qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)

</details>

### art-design

🟠 **Art and design** · Explore node-based image workflows with [`Comfy-Org/ComfyUI`](https://github.com/Comfy-Org/ComfyUI).

<details>
<summary>Browse 91 source repositories</summary>

- [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)
- [ltdrdata/ComfyUI-Manager](https://github.com/ltdrdata/ComfyUI-Manager)
- [AUTOMATIC1111/stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui)
- [lllyasviel/stable-diffusion-webui-forge](https://github.com/lllyasviel/stable-diffusion-webui-forge)
- [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI)
- [huggingface/diffusers](https://github.com/huggingface/diffusers)
- [stability-ai/stablediffusion](https://github.com/stability-ai/stablediffusion)
- [Stability-AI/generative-models](https://github.com/Stability-AI/generative-models)
- [black-forest-labs/flux](https://github.com/black-forest-labs/flux)
- [lllyasviel/Fooocus](https://github.com/lllyasviel/Fooocus)
- [lllyasviel/ControlNet](https://github.com/lllyasviel/ControlNet)
- [lllyasviel/ControlNet-v1-1-nightly](https://github.com/lllyasviel/ControlNet-v1-1-nightly)
- [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN)
- [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)
- [xinntao/BasicSR](https://github.com/xinntao/BasicSR)
- [sczhou/CodeFormer](https://github.com/sczhou/CodeFormer)
- [Sanster/IOPaint](https://github.com/Sanster/IOPaint)
- [easydiffusion/easydiffusion](https://github.com/easydiffusion/easydiffusion)
- [vladmandic/automatic](https://github.com/vladmandic/automatic)
- [cubiq/ComfyUI_IPAdapter_plus](https://github.com/cubiq/ComfyUI_IPAdapter_plus)
- [Fannovel16/comfyui_controlnet_aux](https://github.com/Fannovel16/comfyui_controlnet_aux)
- [Kosinkadink/ComfyUI-Advanced-ControlNet](https://github.com/Kosinkadink/ComfyUI-Advanced-ControlNet)
- [Kosinkadink/ComfyUI-VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
- [kijai/ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes)
- [kijai/ComfyUI-WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper)
- [kijai/ComfyUI-Florence2](https://github.com/kijai/ComfyUI-Florence2)
- [chflame163/ComfyUI_LayerStyle](https://github.com/chflame163/ComfyUI_LayerStyle)
- [rgthree/rgthree-comfy](https://github.com/rgthree/rgthree-comfy)
- [unslothai/unsloth](https://github.com/unslothai/unsloth)
- [ltdrdata/ComfyUI-Impact-Pack](https://github.com/ltdrdata/ComfyUI-Impact-Pack)
- [WASasquatch/was-node-suite-comfyui](https://github.com/WASasquatch/was-node-suite-comfyui)
- [kijai/ComfyUI-HunyuanVideoWrapper](https://github.com/kijai/ComfyUI-HunyuanVideoWrapper)
- [Acly/krita-ai-diffusion](https://github.com/Acly/krita-ai-diffusion)
- [blender/blender](https://github.com/blender/blender)
- [krita/krita](https://github.com/krita/krita)
- [GIMP/gimp](https://github.com/GIMP/gimp)
- [inkscape/inkscape](https://github.com/inkscape/inkscape)
- [penpot/penpot](https://github.com/penpot/penpot)
- [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw)
- [ashawkey/stable-dreamfusion](https://github.com/ashawkey/stable-dreamfusion)
- [tldraw/tldraw](https://github.com/tldraw/tldraw)
- [photopea/photopea](https://github.com/photopea/photopea)
- [darktable-org/darktable](https://github.com/darktable-org/darktable)
- [RawTherapee/RawTherapee](https://github.com/RawTherapee/RawTherapee)
- [facebookresearch/segment-anything](https://github.com/facebookresearch/segment-anything)
- [facebookresearch/sam2](https://github.com/facebookresearch/sam2)
- [IDEA-Research/GroundingDINO](https://github.com/IDEA-Research/GroundingDINO)
- [IDEA-Research/Grounded-Segment-Anything](https://github.com/IDEA-Research/Grounded-Segment-Anything)
- [open-mmlab/mmpose](https://github.com/open-mmlab/mmpose)
- [open-mmlab/mmdetection](https://github.com/open-mmlab/mmdetection)
- [open-mmlab/mmsegmentation](https://github.com/open-mmlab/mmsegmentation)
- [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics)
- [roboflow/supervision](https://github.com/roboflow/supervision)
- [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage)
- [camenduru/stable-diffusion-webui-colab](https://github.com/camenduru/stable-diffusion-webui-colab)
- [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino)
- [divamgupta/diffusionbee-stable-diffusion-ui](https://github.com/divamgupta/diffusionbee-stable-diffusion-ui)
- [hua1995116/awesome-ai-painting](https://github.com/hua1995116/awesome-ai-painting)
- [Baiyuetribe/paper2gui](https://github.com/Baiyuetribe/paper2gui)
- [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)
- [LykosAI/StabilityMatrix](https://github.com/LykosAI/StabilityMatrix)
- [Stability-AI/StableStudio](https://github.com/Stability-AI/StableStudio)
- [leejet/stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp)
- [carson-katri/dream-textures](https://github.com/carson-katri/dream-textures)
- [ZHO-ZHO-ZHO/ComfyUI-Workflows-ZHO](https://github.com/ZHO-ZHO-ZHO/ComfyUI-Workflows-ZHO)
- [MochiDiffusion/MochiDiffusion](https://github.com/MochiDiffusion/MochiDiffusion)
- [TheLastBen/fast-stable-diffusion](https://github.com/TheLastBen/fast-stable-diffusion)
- [XavierXiao/Dreambooth-Stable-Diffusion](https://github.com/XavierXiao/Dreambooth-Stable-Diffusion)
- [cloneofsimo/lora](https://github.com/cloneofsimo/lora)
- [vladmandic/sdnext](https://github.com/vladmandic/sdnext)
- [civitai/civitai](https://github.com/civitai/civitai)
- [AbdullahAlfaraj/Auto-Photoshop-StableDiffusion-Plugin](https://github.com/AbdullahAlfaraj/Auto-Photoshop-StableDiffusion-Plugin)
- [AbdBarho/stable-diffusion-webui-docker](https://github.com/AbdBarho/stable-diffusion-webui-docker)
- [mylxsw/aidea](https://github.com/mylxsw/aidea)
- [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks)
- [11cafe/jaaz](https://github.com/11cafe/jaaz)
- [SkalskiP/courses](https://github.com/SkalskiP/courses)
- [ChatAnyTeam/ChatAny](https://github.com/ChatAnyTeam/ChatAny)
- [Akegarasu/lora-scripts](https://github.com/Akegarasu/lora-scripts)
- [swyxio/ai-notes](https://github.com/swyxio/ai-notes)
- [phodal/understand-prompt](https://github.com/phodal/understand-prompt)
- [Fanghua-Yu/SUPIR](https://github.com/Fanghua-Yu/SUPIR)
- [ATH-MaaS/ComfyUI-Copilot](https://github.com/ATH-MaaS/ComfyUI-Copilot)
- [WeThinkIn/AIGC-Interview-Book](https://github.com/WeThinkIn/AIGC-Interview-Book)
- [philz1337x/clarity-upscaler](https://github.com/philz1337x/clarity-upscaler)
- [pkuliyi2015/multidiffusion-upscaler-for-automatic1111](https://github.com/pkuliyi2015/multidiffusion-upscaler-for-automatic1111)
- [mudler/LocalAI](https://github.com/mudler/LocalAI)
- [Stability-AI/StableSwarmUI](https://github.com/Stability-AI/StableSwarmUI)
- [mcmonkeyprojects/SwarmUI](https://github.com/mcmonkeyprojects/SwarmUI)
- [yangjian102621/geekai](https://github.com/yangjian102621/geekai)
- [nateraw/stable-diffusion-videos](https://github.com/nateraw/stable-diffusion-videos)

</details>

### content-creation

🔴 **Content creation** · Explore speech recognition with [`openai/whisper`](https://github.com/openai/whisper).

<details>
<summary>Browse 92 source repositories</summary>

- [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg)
- [obsproject/obs-studio](https://github.com/obsproject/obs-studio)
- [Audacity/Audacity](https://github.com/Audacity/Audacity)
- [mifi/lossless-cut](https://github.com/mifi/lossless-cut)
- [ml4a/ml4a](https://github.com/ml4a/ml4a)
- [openai/whisper](https://github.com/openai/whisper)
- [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio)
- [rhasspy/piper](https://github.com/rhasspy/piper)
- [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl)
- [coqui-ai/TTS](https://github.com/coqui-ai/TTS)
- [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS)
- [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice)
- [myshell-ai/MeloTTS](https://github.com/myshell-ai/MeloTTS)
- [resemble-ai/resemble-enhance](https://github.com/resemble-ai/resemble-enhance)
- [FunAudioLLM/CosyVoice](https://github.com/FunAudioLLM/CosyVoice)
- [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS)
- [hexgrad/kokoro](https://github.com/hexgrad/kokoro)
- [snakers4/silero-vad](https://github.com/snakers4/silero-vad)
- [snakers4/silero-models](https://github.com/snakers4/silero-models)
- [facebookresearch/demucs](https://github.com/facebookresearch/demucs)
- [deezer/spleeter](https://github.com/deezer/spleeter)
- [Anjok07/ultimatevocalremovergui](https://github.com/Anjok07/ultimatevocalremovergui)
- [lucidrains/audiolm-pytorch](https://github.com/lucidrains/audiolm-pytorch)
- [Audio-AGI/AudioSep](https://github.com/Audio-AGI/AudioSep)
- [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft)
- [audioldm/audioldm2](https://github.com/audioldm/audioldm2)
- [facebookresearch/seamless_communication](https://github.com/facebookresearch/seamless_communication)
- [unslothai/unsloth](https://github.com/unslothai/unsloth)
- [bytedance/LatentSync](https://github.com/bytedance/LatentSync)
- [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker)
- [Rudrabha/Wav2Lip](https://github.com/Rudrabha/Wav2Lip)
- [KwaiVGI/LivePortrait](https://github.com/KwaiVGI/LivePortrait)
- [Tencent/HunyuanVideo](https://github.com/Tencent/HunyuanVideo)
- [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1)
- [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video)
- [THUDM/CogVideo](https://github.com/THUDM/CogVideo)
- [THUDM/CogView3](https://github.com/THUDM/CogView3)
- [guoyww/AnimateDiff](https://github.com/guoyww/AnimateDiff)
- [TencentARC/PhotoMaker](https://github.com/TencentARC/PhotoMaker)
- [instantX-research/InstantID](https://github.com/instantX-research/InstantID)
- [storyicon/comfyui_segment_anything](https://github.com/storyicon/comfyui_segment_anything)
- [moviepy/moviepy](https://github.com/moviepy/moviepy)
- [kdenlive/kdenlive](https://github.com/kdenlive/kdenlive)
- [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt)
- [shotcut/shotcut](https://github.com/shotcut/shotcut)
- [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit)
- [manimcommunity/manim](https://github.com/manimcommunity/manim)
- [3b1b/manim](https://github.com/3b1b/manim)
- [remotion-dev/remotion](https://github.com/remotion-dev/remotion)
- [video-dev/hls.js](https://github.com/video-dev/hls.js)
- [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)
- [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage)
- [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)
- [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS)
- [OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM)
- [babysor/MockingBird](https://github.com/babysor/MockingBird)
- [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar)
- [index-tts/index-tts](https://github.com/index-tts/index-tts)
- [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice)
- [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)
- [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans)
- [nari-labs/dia](https://github.com/nari-labs/dia)
- [leon-ai/leon](https://github.com/leon-ai/leon)
- [abus-aikorea/voice-pro](https://github.com/abus-aikorea/voice-pro)
- [rany2/edge-tts](https://github.com/rany2/edge-tts)
- [open-mmlab/Amphion](https://github.com/open-mmlab/Amphion)
- [mozilla/TTS](https://github.com/mozilla/TTS)
- [espnet/espnet](https://github.com/espnet/espnet)
- [netease-youdao/EmotiVoice](https://github.com/netease-youdao/EmotiVoice)
- [Neywa-Labs/mlx-audio](https://github.com/Neywa-Labs/mlx-audio)
- [jaywalnut310/vits](https://github.com/jaywalnut310/vits)
- [espeak-ng/espeak-ng](https://github.com/espeak-ng/espeak-ng)
- [argmaxinc/argmax-oss-swift](https://github.com/argmaxinc/argmax-oss-swift)
- [promptslab/Awesome-Prompt-Engineering](https://github.com/promptslab/Awesome-Prompt-Engineering)
- [dograh-hq/dograh](https://github.com/dograh-hq/dograh)
- [yl4579/StyleTTS2](https://github.com/yl4579/StyleTTS2)
- [denizsafak/abogen](https://github.com/denizsafak/abogen)
- [liuzhao1225/YouDub-Desktop](https://github.com/liuzhao1225/YouDub-Desktop)
- [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI)
- [pollinations/pollinations](https://github.com/pollinations/pollinations)
- [AhmadHassan-BTed/B](https://github.com/AhmadHassan-BTed/B)
- [MoonInTheRiver/DiffSinger](https://github.com/MoonInTheRiver/DiffSinger)
- [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp)
- [OpenMOSS/MOSS-TTS-Nano](https://github.com/OpenMOSS/MOSS-TTS-Nano)
- [gradio-app/fastrtc](https://github.com/gradio-app/fastrtc)
- [OpenMOSS/MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS)
- [collabora/WhisperLive](https://github.com/collabora/WhisperLive)
- [metavoiceio/metavoice-src](https://github.com/metavoiceio/metavoice-src)
- [IAHispano/Applio](https://github.com/IAHispano/Applio)
- [QwenAudio/qwen-audio-agent](https://github.com/QwenAudio/qwen-audio-agent)
- [KoljaB/RealtimeTTS](https://github.com/KoljaB/RealtimeTTS)

</details>

### research-data

🔵 **Research and data** · Query local data with SQL with [`duckdb/duckdb`](https://github.com/duckdb/duckdb).

<details>
<summary>Browse 124 source repositories</summary>

- [qdrant/qdrant](https://github.com/qdrant/qdrant)
- [jupyterlab/jupyterlab](https://github.com/jupyterlab/jupyterlab)
- [jupyter/notebook](https://github.com/jupyter/notebook)
- [jupyterhub/jupyterhub](https://github.com/jupyterhub/jupyterhub)
- [unity-technologies/ml-agents](https://github.com/unity-technologies/ml-agents)
- [pandas-dev/pandas](https://github.com/pandas-dev/pandas)
- [huggingface/transformers](https://github.com/huggingface/transformers)
- [numpy/numpy](https://github.com/numpy/numpy)
- [scipy/scipy](https://github.com/scipy/scipy)
- [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn)
- [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib)
- [apache/airflow](https://github.com/apache/airflow)
- [pytorch/pytorch](https://github.com/pytorch/pytorch)
- [mwaskom/seaborn](https://github.com/mwaskom/seaborn)
- [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow)
- [plotly/plotly.py](https://github.com/plotly/plotly.py)
- [keras-team/keras](https://github.com/keras-team/keras)
- [bokeh/bokeh](https://github.com/bokeh/bokeh)
- [altair-viz/altair](https://github.com/altair-viz/altair)
- [streamlit/streamlit](https://github.com/streamlit/streamlit)
- [gradio-app/gradio](https://github.com/gradio-app/gradio)
- [marimo-team/marimo](https://github.com/marimo-team/marimo)
- [pola-rs/polars](https://github.com/pola-rs/polars)
- [duckdb/duckdb](https://github.com/duckdb/duckdb)
- [apache/arrow](https://github.com/apache/arrow)
- [dask/dask](https://github.com/dask/dask)
- [rapidsai/cudf](https://github.com/rapidsai/cudf)
- [statsmodels/statsmodels](https://github.com/statsmodels/statsmodels)
- [pymc-devs/pymc](https://github.com/pymc-devs/pymc)
- [pycaret/pycaret](https://github.com/pycaret/pycaret)
- [automl/auto-sklearn](https://github.com/automl/auto-sklearn)
- [autogluon/autogluon](https://github.com/autogluon/autogluon)
- [optuna/optuna](https://github.com/optuna/optuna)
- [hyperopt/hyperopt](https://github.com/hyperopt/hyperopt)
- [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners)
- [microsoft/FLAML](https://github.com/microsoft/FLAML)
- [mlflow/mlflow](https://github.com/mlflow/mlflow)
- [wandb/wandb](https://github.com/wandb/wandb)
- [Lightning-AI/pytorch-lightning](https://github.com/Lightning-AI/pytorch-lightning)
- [aimhubio/aim](https://github.com/aimhubio/aim)
- [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed)
- [huggingface/datasets](https://github.com/huggingface/datasets)
- [great-expectations/great_expectations](https://github.com/great-expectations/great_expectations)
- [pandera-dev/pandera](https://github.com/pandera-dev/pandera)
- [dbt-labs/dbt-core](https://github.com/dbt-labs/dbt-core)
- [onnx/onnx](https://github.com/onnx/onnx)
- [Tesseract-OCR/tesseract](https://github.com/Tesseract-OCR/tesseract)
- [apache/superset](https://github.com/apache/superset)
- [fastai/fastai](https://github.com/fastai/fastai)
- [metabase/metabase](https://github.com/metabase/metabase)
- [fastai/fastbook](https://github.com/fastai/fastbook)
- [ray-project/ray](https://github.com/ray-project/ray)
- [observablehq/plot](https://github.com/observablehq/plot)
- [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- [apache/echarts](https://github.com/apache/echarts)
- [d2l-ai/d2l-en](https://github.com/d2l-ai/d2l-en)
- [ydataai/ydata-profiling](https://github.com/ydataai/ydata-profiling)
- [mlabonne/llm-course](https://github.com/mlabonne/llm-course)
- [pytorch/vision](https://github.com/pytorch/vision)
- [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)
- [opencv/opencv](https://github.com/opencv/opencv)
- [albumentations-team/albumentations](https://github.com/albumentations-team/albumentations)
- [scikit-image/scikit-image](https://github.com/scikit-image/scikit-image)
- [open-mmlab/mmengine](https://github.com/open-mmlab/mmengine)
- [open-mmlab/mmcv](https://github.com/open-mmlab/mmcv)
- [huggingface/evaluate](https://github.com/huggingface/evaluate)
- [eleutherai/lm-evaluation-harness](https://github.com/eleutherai/lm-evaluation-harness)
- [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics)
- [openai/evals](https://github.com/openai/evals)
- [roboflow/supervision](https://github.com/roboflow/supervision)
- [allenai/allennlp](https://github.com/allenai/allennlp)
- [explosion/spaCy](https://github.com/explosion/spaCy)
- [nltk/nltk](https://github.com/nltk/nltk)
- [stanfordnlp/stanza](https://github.com/stanfordnlp/stanza)
- [facebookresearch/fastText](https://github.com/facebookresearch/fastText)
- [gensim/gensim](https://github.com/gensim/gensim)
- [CLTK/cltk](https://github.com/CLTK/cltk)
- [CAMeL-Lab/camel_tools](https://github.com/CAMeL-Lab/camel_tools)
- [aub-mind/arabert](https://github.com/aub-mind/arabert)
- [langdetect/langdetect](https://github.com/langdetect/langdetect)
- [Developer-Y/cs-video-courses](https://github.com/Developer-Y/cs-video-courses)
- [d2l-ai/d2l-zh](https://github.com/d2l-ai/d2l-zh)
- [binhnguyennus/awesome-scalability](https://github.com/binhnguyennus/awesome-scalability)
- [patchy631/ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub)
- [openbq-org/OpenBB](https://github.com/openbq-org/OpenBB)
- [NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques)
- [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners)
- [f/prompts.chat](https://github.com/f/prompts.chat)
- [labmlai/annotated_deep_learning_paper_implementations](https://github.com/labmlai/annotated_deep_learning_paper_implementations)
- [deepfakes/faceswap](https://github.com/deepfakes/faceswap)
- [ageitgey/face_recognition](https://github.com/ageitgey/face_recognition)
- [Avik-Jain/100-Days-Of-ML-Code](https://github.com/Avik-Jain/100-Days-Of-ML-Code)
- [microsoft/qlib](https://github.com/microsoft/qlib)
- [GokuMohandas/Made-With-ML](https://github.com/GokuMohandas/Made-With-ML)
- [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents)
- [JuliaLang/julia](https://github.com/JuliaLang/julia)
- [aymericdamien/TensorFlow-Examples](https://github.com/aymericdamien/TensorFlow-Examples)
- [AccumulateMore/CV](https://github.com/AccumulateMore/CV)
- [photoprism/photoprism](https://github.com/photoprism/photoprism)
- [google-research/google-research](https://github.com/google-research/google-research)
- [fengdu78/Coursera-ML-AndrewNg-Notes](https://github.com/fengdu78/Coursera-ML-AndrewNg-Notes)
- [dipakkr/awesome-ai-engineering](https://github.com/dipakkr/awesome-ai-engineering)
- [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe)
- [ashishpatel26/500-AI-Machine-learning-Deep-learning-Computer-vision-NLP-Projects-with-code](https://github.com/ashishpatel26/500-AI-Machine-learning-Deep-learning-Computer-vision-NLP-Projects-with-code)
- [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch)
- [LAION-AI/Open-Assistant](https://github.com/LAION-AI/Open-Assistant)
- [TheAlgorithms/C-Plus-Plus](https://github.com/TheAlgorithms/C-Plus-Plus)
- [Fincept-Corporation/FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal)
- [openai/CLIP](https://github.com/openai/CLIP)
- [CMU-Perceptual-Computing-Lab/openpose](https://github.com/CMU-Perceptual-Computing-Lab/openpose)
- [BVLC/caffe](https://github.com/BVLC/caffe)
- [lutzroeder/netron](https://github.com/lutzroeder/netron)
- [eriklindernoren/ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch)
- [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader)
- [AMAI-GmbH/AI-Expert-Roadmap](https://github.com/AMAI-GmbH/AI-Expert-Roadmap)
- [eugeneyan/applied-ml](https://github.com/eugeneyan/applied-ml)
- [harvard-edge/cs249r_book](https://github.com/harvard-edge/cs249r_book)
- [academic/awesome-datascience](https://github.com/academic/awesome-datascience)
- [modular/modular](https://github.com/modular/modular)
- [JaidedAI/EasyOCR](https://github.com/JaidedAI/EasyOCR)
- [srbhr/Resume-Matcher](https://github.com/srbhr/Resume-Matcher)
- [donnemartin/data-science-ipython-notebooks](https://github.com/donnemartin/data-science-ipython-notebooks)
- [ChristosChristofidis/awesome-deep-learning](https://github.com/ChristosChristofidis/awesome-deep-learning)
- [dmlc/xgboost](https://github.com/dmlc/xgboost)

</details>

### automation-business

🟡 **Automation and business** · Explore workflow automation with [`n8n-io/n8n`](https://github.com/n8n-io/n8n).

<details>
<summary>Browse 101 source repositories</summary>

- [n8n-io/n8n](https://github.com/n8n-io/n8n)
- [activepieces/activepieces](https://github.com/activepieces/activepieces)
- [langgenius/dify](https://github.com/langgenius/dify)
- [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise)
- [langflow-ai/langflow](https://github.com/langflow-ai/langflow)
- [windmill-labs/windmill](https://github.com/windmill-labs/windmill)
- [Kestra-io/kestra](https://github.com/Kestra-io/kestra)
- [apache/airflow](https://github.com/apache/airflow)
- [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect)
- [dagster-io/dagster](https://github.com/dagster-io/dagster)
- [temporalio/temporal](https://github.com/temporalio/temporal)
- [celery/celery](https://github.com/celery/celery)
- [nats-io/nats-server](https://github.com/nats-io/nats-server)
- [rabbitmq/rabbitmq-server](https://github.com/rabbitmq/rabbitmq-server)
- [apache/kafka](https://github.com/apache/kafka)
- [apache/pulsar](https://github.com/apache/pulsar)
- [huginn/huginn](https://github.com/huginn/huginn)
- [Node-RED/node-red](https://github.com/Node-RED/node-red)
- [browser-use/browser-use](https://github.com/browser-use/browser-use)
- [microsoft/OmniParser](https://github.com/microsoft/OmniParser)
- [microsoft/markitdown](https://github.com/microsoft/markitdown)
- [scrapy/scrapy](https://github.com/scrapy/scrapy)
- [ScrapeGraphAI/Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai)
- [mendableai/firecrawl](https://github.com/mendableai/firecrawl)
- [apify/crawlee](https://github.com/apify/crawlee)
- [microsoft/PowerToys](https://github.com/microsoft/PowerToys)
- [autohotkey/AutoHotkey](https://github.com/autohotkey/AutoHotkey)
- [pywinauto/pywinauto](https://github.com/pywinauto/pywinauto)
- [asweigart/pyautogui](https://github.com/asweigart/pyautogui)
- [robotframework/robotframework](https://github.com/robotframework/robotframework)
- [libreoffice/core](https://github.com/libreoffice/core)
- [onlyoffice/DocumentServer](https://github.com/onlyoffice/DocumentServer)
- [pandoc/pandoc](https://github.com/pandoc/pandoc)
- [python-openxml/python-docx](https://github.com/python-openxml/python-docx)
- [openpyxl/openpyxl](https://github.com/openpyxl/openpyxl)
- [docx4j/docx4j](https://github.com/docx4j/docx4j)
- [marp-team/marp-cli](https://github.com/marp-team/marp-cli)
- [reveal/reveal.js](https://github.com/reveal/reveal.js)
- [typst/typst](https://github.com/typst/typst)
- [quarto-dev/quarto-cli](https://github.com/quarto-dev/quarto-cli)
- [paperless-ngx/paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)
- [nextcloud/server](https://github.com/nextcloud/server)
- [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy)
- [logseq/logseq](https://github.com/logseq/logseq)
- [TriliumNext/Trilium](https://github.com/TriliumNext/Trilium)
- [siyuan-note/siyuan](https://github.com/siyuan-note/siyuan)
- [standardnotes/app](https://github.com/standardnotes/app)
- [joplin/joplin](https://github.com/joplin/joplin)
- [nocodb/nocodb](https://github.com/nocodb/nocodb)
- [baserow/baserow](https://github.com/baserow/baserow)
- [supabase/supabase](https://github.com/supabase/supabase)
- [appwrite/appwrite](https://github.com/appwrite/appwrite)
- [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase)
- [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith)
- [ToolJet/ToolJet](https://github.com/ToolJet/ToolJet)
- [budibase/budibase](https://github.com/budibase/budibase)
- [frappe/erpnext](https://github.com/frappe/erpnext)
- [odoo/odoo](https://github.com/odoo/odoo)
- [microsoft/playwright](https://github.com/microsoft/playwright)
- [puppeteer/puppeteer](https://github.com/puppeteer/puppeteer)
- [stablyai/orca](https://github.com/stablyai/orca)
- [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)
- [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling)
- [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)
- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- [cypress-io/cypress](https://github.com/cypress-io/cypress)
- [simstudioai/sim](https://github.com/simstudioai/sim)
- [usebruno/bruno](https://github.com/usebruno/bruno)
- [fastlane/fastlane](https://github.com/fastlane/fastlane)
- [cobusgreyling/loop-engineering](https://github.com/cobusgreyling/loop-engineering)
- [Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)
- [leon-ai/leon](https://github.com/leon-ai/leon)
- [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)
- [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI)
- [feder-cr/Jobs_Applier_AI_Agent](https://github.com/feder-cr/Jobs_Applier_AI_Agent)
- [googleworkspace/cli](https://github.com/googleworkspace/cli)
- [FujiwaraChoki/MoneyPrinterV2](https://github.com/FujiwaraChoki/MoneyPrinterV2)
- [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)
- [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)
- [citrolabs/ego-lite](https://github.com/citrolabs/ego-lite)
- [hashicorp/vagrant](https://github.com/hashicorp/vagrant)
- [enescingoz/awesome-n8n-templates](https://github.com/enescingoz/awesome-n8n-templates)
- [arendst/Tasmota](https://github.com/arendst/Tasmota)
- [semantic-release/semantic-release](https://github.com/semantic-release/semantic-release)
- [coleam00/Archon](https://github.com/coleam00/Archon)
- [Skyvern-AI/skyvern](https://github.com/Skyvern-AI/skyvern)
- [ImranR98/Obtainium](https://github.com/ImranR98/Obtainium)
- [appium/appium](https://github.com/appium/appium)
- [Usagi-org/ai-goofish-monitor](https://github.com/Usagi-org/ai-goofish-monitor)
- [AutomaApp/automa](https://github.com/AutomaApp/automa)
- [Avaiga/taipy](https://github.com/Avaiga/taipy)
- [getmaxun/maxun](https://github.com/getmaxun/maxun)
- [InstaPy/InstaPy](https://github.com/InstaPy/InstaPy)
- [lowlighter/metrics](https://github.com/lowlighter/metrics)
- [triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev)
- [Hammerspoon/hammerspoon](https://github.com/Hammerspoon/hammerspoon)
- [microsoft/RD-Agent](https://github.com/microsoft/RD-Agent)
- [ansible/awx](https://github.com/ansible/awx)
- [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers)
- [waooAI/waoowaoo](https://github.com/waooAI/waoowaoo)

</details>

### mcp-agents

🟣 **MCP and agents** · Study example server implementations with [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers).

<details>
<summary>Browse 124 source repositories</summary>

- [n8n-io/n8n](https://github.com/n8n-io/n8n)
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- [open-webui/open-webui](https://github.com/open-webui/open-webui)
- [activepieces/activepieces](https://github.com/activepieces/activepieces)
- [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk)
- [langgenius/dify](https://github.com/langgenius/dify)
- [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk)
- [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector)
- [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry)
- [github/github-mcp-server](https://github.com/github/github-mcp-server)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [upstash/context7](https://github.com/upstash/context7)
- [mark3labs/mcp-go](https://github.com/mark3labs/mcp-go)
- [jlowin/fastmcp](https://github.com/jlowin/fastmcp)
- [docker/mcp-gateway](https://github.com/docker/mcp-gateway)
- [docker/mcp-registry](https://github.com/docker/mcp-registry)
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)
- [wong2/awesome-mcp-servers](https://github.com/wong2/awesome-mcp-servers)
- [appcypher/awesome-mcp-servers](https://github.com/appcypher/awesome-mcp-servers)
- [anthropics/skills](https://github.com/anthropics/skills)
- [agentskills/agentskills](https://github.com/agentskills/agentskills)
- [openai/skills](https://github.com/openai/skills)
- [browser-use/browser-use](https://github.com/browser-use/browser-use)
- [obra/superpowers](https://github.com/obra/superpowers)
- [vercel-labs/skills](https://github.com/vercel-labs/skills)
- [deepset-ai/haystack](https://github.com/deepset-ai/haystack)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)
- [microsoft/skills](https://github.com/microsoft/skills)
- [huggingface/skills](https://github.com/huggingface/skills)
- [ComposioHQ/composio](https://github.com/ComposioHQ/composio)
- [composiohq/agent-orchestrator](https://github.com/composiohq/agent-orchestrator)
- [supercorp-ai/supergateway](https://github.com/supercorp-ai/supergateway)
- [supercorp-ai/superinterface](https://github.com/supercorp-ai/superinterface)
- [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge)
- [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use)
- [stacklok/toolhive](https://github.com/stacklok/toolhive)
- [cloudflare/agents](https://github.com/cloudflare/agents)
- [cloudflare/mcp-server-cloudflare](https://github.com/cloudflare/mcp-server-cloudflare)
- [aws/aws-mcp-server](https://github.com/aws/aws-mcp-server)
- [awslabs/mcp](https://github.com/awslabs/mcp)
- [googleapis/genai-toolbox](https://github.com/googleapis/genai-toolbox)
- [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server)
- [tavily-ai/tavily-mcp](https://github.com/tavily-ai/tavily-mcp)
- [exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server)
- [browserbase/mcp-server-browserbase](https://github.com/browserbase/mcp-server-browserbase)
- [microsoft/azure-mcp](https://github.com/microsoft/azure-mcp)
- [chroma-core/chroma-mcp](https://github.com/chroma-core/chroma-mcp)
- [qdrant/mcp-server-qdrant](https://github.com/qdrant/mcp-server-qdrant)
- [neon/ai](https://github.com/neon/ai)
- [pgplex/pg-mcp-server](https://github.com/pgplex/pg-mcp-server)
- [lastmile-ai/mcp-agent](https://github.com/lastmile-ai/mcp-agent)
- [siyuan-note/siyuan](https://github.com/siyuan-note/siyuan)
- [docker/mcp-servers](https://github.com/docker/mcp-servers)
- [OpenBMB/AgentVerse](https://github.com/OpenBMB/AgentVerse)
- [openai/swarm](https://github.com/openai/swarm)
- [microsoft/TaskWeaver](https://github.com/microsoft/TaskWeaver)
- [agno-agi/agno](https://github.com/agno-agi/agno)
- [superagent-ai/superagent](https://github.com/superagent-ai/superagent)
- [e2b-dev/E2B](https://github.com/e2b-dev/E2B)
- [affaan-m/ECC](https://github.com/affaan-m/ECC)
- [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)
- [morluto/rea](https://github.com/morluto/rea)
- [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)
- [farion1231/cc-switch](https://github.com/farion1231/cc-switch)
- [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling)
- [Snailclimb/JavaGuide](https://github.com/Snailclimb/JavaGuide)
- [patchy631/ai-engineering-hub](https://github.com/patchy631/ai-engineering-hub)
- [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)
- [ruvnet/RuView](https://github.com/ruvnet/RuView)
- [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)
- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- [koala73/worldmonitor](https://github.com/koala73/worldmonitor)
- [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- [simstudioai/sim](https://github.com/simstudioai/sim)
- [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute)
- [labring/FastGPT](https://github.com/labring/FastGPT)
- [lobehub/lobehub](https://github.com/lobehub/lobehub)
- [ruvnet/ruflo](https://github.com/ruvnet/ruflo)
- [xerj-org/xerj](https://github.com/xerj-org/xerj)
- [netdata/netdata](https://github.com/netdata/netdata)
- [paperclipai/paperclip](https://github.com/paperclipai/paperclip)
- [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI)
- [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents)
- [aaif-goose/goose](https://github.com/aaif-goose/goose)
- [HKUDS/nanobot](https://github.com/HKUDS/nanobot)
- [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp)
- [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)
- [liyupi/ai-guide](https://github.com/liyupi/ai-guide)
- [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop)
- [Kong/kong](https://github.com/Kong/kong)
- [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai)
- [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app)
- [wshobson/agents](https://github.com/wshobson/agents)
- [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch)
- [mksglu/context-mode](https://github.com/mksglu/context-mode)
- [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom)
- [drawdb-io/drawdb](https://github.com/drawdb-io/drawdb)
- [mindsdb/mindshub](https://github.com/mindsdb/mindshub)
- [PDFMathTranslate/PDFMathTranslate](https://github.com/PDFMathTranslate/PDFMathTranslate)
- [agentscope-ai/QwenPaw](https://github.com/agentscope-ai/QwenPaw)
- [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates)
- [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32)
- [qier222/YesPlayMusic](https://github.com/qier222/YesPlayMusic)
- [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar)
- [alibaba/nacos](https://github.com/alibaba/nacos)
- [bojieli/ai-agent-book](https://github.com/bojieli/ai-agent-book)
- [t8y2/dbx](https://github.com/t8y2/dbx)
- [MemPalace/mempalace](https://github.com/MemPalace/mempalace)
- [atuinsh/atuin](https://github.com/atuinsh/atuin)
- [every-app/open-seo](https://github.com/every-app/open-seo)
- [mastra-ai/mastra](https://github.com/mastra-ai/mastra)
- [yamadashy/repomix](https://github.com/yamadashy/repomix)
- [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio)
- [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)
- [mudler/LocalAI](https://github.com/mudler/LocalAI)
- [alibaba/page-agent](https://github.com/alibaba/page-agent)
- [yikart/AiToEarn](https://github.com/yikart/AiToEarn)
- [jeecgboot/JeecgBoot](https://github.com/jeecgboot/JeecgBoot)
- [PrefectHQ/fastmcp](https://github.com/PrefectHQ/fastmcp)
- [AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot)
- [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)

</details>

### security-privacy

🟢 **Security and privacy** · Review secret detection tooling with [`gitleaks/gitleaks`](https://github.com/gitleaks/gitleaks).

<details>
<summary>Browse 91 source repositories</summary>

- [aquasecurity/trivy](https://github.com/aquasecurity/trivy)
- [anchore/grype](https://github.com/anchore/grype)
- [anchore/syft](https://github.com/anchore/syft)
- [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks)
- [trufflesecurity/trufflehog](https://github.com/trufflesecurity/trufflehog)
- [semgrep/semgrep](https://github.com/semgrep/semgrep)
- [google/osv-scanner](https://github.com/google/osv-scanner)
- [ossf/scorecard](https://github.com/ossf/scorecard)
- [sigstore/cosign](https://github.com/sigstore/cosign)
- [CycloneDX/cyclonedx-python](https://github.com/CycloneDX/cyclonedx-python)
- [PyCQA/bandit](https://github.com/PyCQA/bandit)
- [PyCQA/pylint](https://github.com/PyCQA/pylint)
- [PyCQA/flake8](https://github.com/PyCQA/flake8)
- [safetycli/safety](https://github.com/safetycli/safety)
- [pypa/pip-audit](https://github.com/pypa/pip-audit)
- [open-policy-agent/opa](https://github.com/open-policy-agent/opa)
- [kyverno/kyverno](https://github.com/kyverno/kyverno)
- [falcosecurity/falco](https://github.com/falcosecurity/falco)
- [crowdsecurity/crowdsec](https://github.com/crowdsecurity/crowdsec)
- [wazuh/wazuh](https://github.com/wazuh/wazuh)
- [osquery/osquery](https://github.com/osquery/osquery)
- [zeek/zeek](https://github.com/zeek/zeek)
- [cisagov/ScubaGear](https://github.com/cisagov/ScubaGear)
- [cisagov/ScubaGoggles](https://github.com/cisagov/ScubaGoggles)
- [protectai/llm-guard](https://github.com/protectai/llm-guard)
- [protectai/modelscan](https://github.com/protectai/modelscan)
- [NVIDIA/garak](https://github.com/NVIDIA/garak)
- [NVIDIA/NeMo-Guardrails](https://github.com/NVIDIA/NeMo-Guardrails)
- [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails)
- [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama)
- [microsoft/AI-Red-Teaming-Playground](https://github.com/microsoft/AI-Red-Teaming-Playground)
- [microsoft/PyRIT](https://github.com/microsoft/PyRIT)
- [hashicorp/vault](https://github.com/hashicorp/vault)
- [getsops/sops](https://github.com/getsops/sops)
- [bitwarden/clients](https://github.com/bitwarden/clients)
- [keepassxreboot/keepassxc](https://github.com/keepassxreboot/keepassxc)
- [age-encryption/age](https://github.com/age-encryption/age)
- [wireguard/wireguard-tools](https://github.com/wireguard/wireguard-tools)
- [tailscale/tailscale](https://github.com/tailscale/tailscale)
- [searxng/searxng](https://github.com/searxng/searxng)
- [caddyserver/caddy](https://github.com/caddyserver/caddy)
- [traefik/traefik](https://github.com/traefik/traefik)
- [nginx/nginx](https://github.com/nginx/nginx)
- [prometheus/prometheus](https://github.com/prometheus/prometheus)
- [grafana/grafana](https://github.com/grafana/grafana)
- [grafana/loki](https://github.com/grafana/loki)
- [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector)
- [standardnotes/app](https://github.com/standardnotes/app)
- [getsentry/sentry](https://github.com/getsentry/sentry)
- [awesome-selfhosted/awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted)
- [Raphire/Win11Debloat](https://github.com/Raphire/Win11Debloat)
- [Gathin23/cleanyourtv](https://github.com/Gathin23/cleanyourtv)
- [AdguardTeam/AdGuardHome](https://github.com/AdguardTeam/AdGuardHome)
- [lissy93/web-check](https://github.com/lissy93/web-check)
- [StevenBlack/hosts](https://github.com/StevenBlack/hosts)
- [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)
- [ente/ente](https://github.com/ente/ente)
- [plausible/analytics](https://github.com/plausible/analytics)
- [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists)
- [leon-ai/leon](https://github.com/leon-ai/leon)
- [hwdsl2/setup-ipsec-vpn](https://github.com/hwdsl2/setup-ipsec-vpn)
- [ungoogled-software/ungoogled-chromium](https://github.com/ungoogled-software/ungoogled-chromium)
- [AprilNEA/OpenLogi](https://github.com/AprilNEA/OpenLogi)
- [komi-store/komi-store](https://github.com/komi-store/komi-store)
- [super-productivity/super-productivity](https://github.com/super-productivity/super-productivity)
- [imputnet/helium](https://github.com/imputnet/helium)
- [mikeroyal/Self-Hosting-Guide](https://github.com/mikeroyal/Self-Hosting-Guide)
- [lissy93/personal-security-checklist](https://github.com/lissy93/personal-security-checklist)
- [FreeTubeApp/FreeTube](https://github.com/FreeTubeApp/FreeTube)
- [drduh/macOS-Security-and-Privacy-Guide](https://github.com/drduh/macOS-Security-and-Privacy-Guide)
- [Atlas-OS/Atlas](https://github.com/Atlas-OS/Atlas)
- [matomo-org/matomo](https://github.com/matomo-org/matomo)
- [allinurl/goaccess](https://github.com/allinurl/goaccess)
- [0x192/universal-android-debloater](https://github.com/0x192/universal-android-debloater)
- [ImranR98/Obtainium](https://github.com/ImranR98/Obtainium)
- [pluja/awesome-privacy](https://github.com/pluja/awesome-privacy)
- [simplex-chat/simplex-chat](https://github.com/simplex-chat/simplex-chat)
- [hellzerg/optimizer](https://github.com/hellzerg/optimizer)
- [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense)
- [alam00000/bentopdf](https://github.com/alam00000/bentopdf)
- [cryptomator/cryptomator](https://github.com/cryptomator/cryptomator)
- [gotify/server](https://github.com/gotify/server)
- [organicmaps/organicmaps](https://github.com/organicmaps/organicmaps)
- [angristan/openvpn-install](https://github.com/angristan/openvpn-install)
- [memstechtips/Winhance](https://github.com/memstechtips/Winhance)
- [alphacep/vosk-api](https://github.com/alphacep/vosk-api)
- [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN)
- [streetwriters/notesnook](https://github.com/streetwriters/notesnook)
- [safing/portmaster](https://github.com/safing/portmaster)
- [itsfatduck/optimizerDuck](https://github.com/itsfatduck/optimizerDuck)
- [zoicware/RemoveWindowsAI](https://github.com/zoicware/RemoveWindowsAI)

</details>

### local-ai-beginners

🔵 **Local AI for beginners** · Explore a browser interface for local models with [`open-webui/open-webui`](https://github.com/open-webui/open-webui).

<details>
<summary>Browse 89 source repositories</summary>

- [open-webui/open-webui](https://github.com/open-webui/open-webui)
- [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)
- [menloresearch/jan](https://github.com/menloresearch/jan)
- [LMStudioAI/lmstudio.js](https://github.com/LMStudioAI/lmstudio.js)
- [nomic-ai/gpt4all](https://github.com/nomic-ai/gpt4all)
- [openai/whisper](https://github.com/openai/whisper)
- [oobabooga/text-generation-webui](https://github.com/oobabooga/text-generation-webui)
- [lostruins/koboldcpp](https://github.com/lostruins/koboldcpp)
- [KoboldAI/KoboldAI-Client](https://github.com/KoboldAI/KoboldAI-Client)
- [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern)
- [lencx/ChatGPT](https://github.com/lencx/ChatGPT)
- [ChatGPTNextWeb/NextChat](https://github.com/ChatGPTNextWeb/NextChat)
- [lobehub/lobe-chat](https://github.com/lobehub/lobe-chat)
- [danny-avila/LibreChat](https://github.com/danny-avila/LibreChat)
- [big-AGI/big-AGI](https://github.com/big-AGI/big-AGI)
- [mckaywrigley/chatbot-ui](https://github.com/mckaywrigley/chatbot-ui)
- [ymcui/Chinese-LLaMA-Alpaca](https://github.com/ymcui/Chinese-LLaMA-Alpaca)
- [microsoft/guidance](https://github.com/microsoft/guidance)
- [OpenInterpreter/open-interpreter](https://github.com/OpenInterpreter/open-interpreter)
- [openai/gpt-2](https://github.com/openai/gpt-2)
- [karpathy/nanoGPT](https://github.com/karpathy/nanoGPT)
- [karpathy/llm.c](https://github.com/karpathy/llm.c)
- [karpathy/minGPT](https://github.com/karpathy/minGPT)
- [karpathy/nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero)
- [karpathy/micrograd](https://github.com/karpathy/micrograd)
- [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners)
- [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)
- [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners)
- [microsoft/Data-Science-For-Beginners](https://github.com/microsoft/Data-Science-For-Beginners)
- [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)
- [dair-ai/ML-YouTube-Courses](https://github.com/dair-ai/ML-YouTube-Courses)
- [huggingface/course](https://github.com/huggingface/course)
- [huggingface/agents-course](https://github.com/huggingface/agents-course)
- [fullstackdeeplearning/llm-bootcamp](https://github.com/fullstackdeeplearning/llm-bootcamp)
- [DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)
- [DataTalksClub/mlops-zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)
- [fastai/fastai](https://github.com/fastai/fastai)
- [fastai/fastbook](https://github.com/fastai/fastbook)
- [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- [d2l-ai/d2l-en](https://github.com/d2l-ai/d2l-en)
- [mlabonne/llm-course](https://github.com/mlabonne/llm-course)
- [mlabonne/llm-datasets](https://github.com/mlabonne/llm-datasets)
- [lmarena/arena-hard-auto](https://github.com/lmarena/arena-hard-auto)
- [nexusflow/NexusRaven-V2](https://github.com/nexusflow/NexusRaven-V2)
- [pytorch/tutorials](https://github.com/pytorch/tutorials)
- [NVIDIA/cuda-samples](https://github.com/NVIDIA/cuda-samples)
- [ollama/ollama-js](https://github.com/ollama/ollama-js)
- [huggingface/chat-ui](https://github.com/huggingface/chat-ui)
- [mozilla-ai/llamafile](https://github.com/mozilla-ai/llamafile)
- [MakazhanAlpamys/Soup](https://github.com/MakazhanAlpamys/Soup)
- [LearningCircuit/local-deep-research](https://github.com/LearningCircuit/local-deep-research)
- [open-multi-agent/open-multi-agent](https://github.com/open-multi-agent/open-multi-agent)
- [simplexai-labs/linger](https://github.com/simplexai-labs/linger)
- [maziyarpanahi/openmed](https://github.com/maziyarpanahi/openmed)
- [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)
- [AienTech/dossier](https://github.com/AienTech/dossier)
- [vinta/pangu.js](https://github.com/vinta/pangu.js)
- [raullenchai/Rapid-MLX](https://github.com/raullenchai/Rapid-MLX)
- [langroid/langroid](https://github.com/langroid/langroid)
- [mw00/project-maya](https://github.com/mw00/project-maya)
- [deta/surf](https://github.com/deta/surf)
- [HKUDS/nanobot](https://github.com/HKUDS/nanobot)
- [nicedreamzapp/claude-code-local](https://github.com/nicedreamzapp/claude-code-local)
- [AtomicBot-ai/atomic-agent](https://github.com/AtomicBot-ai/atomic-agent)
- [iamajmeena/neonclipping](https://github.com/iamajmeena/neonclipping)
- [rafska/awesome-local-llm](https://github.com/rafska/awesome-local-llm)
- [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)
- [youssofal/MTPLX](https://github.com/youssofal/MTPLX)
- [AtomicBot-ai/Atomic-Chat](https://github.com/AtomicBot-ai/Atomic-Chat)
- [Pinvou/pinvou-agent](https://github.com/Pinvou/pinvou-agent)
- [ddalcu/mlx-serve](https://github.com/ddalcu/mlx-serve)
- [dograh-hq/dograh](https://github.com/dograh-hq/dograh)
- [syv-ai/HyperQwen](https://github.com/syv-ai/HyperQwen)
- [itayinbarr/little-coder](https://github.com/itayinbarr/little-coder)
- [simplexai-labs/PolyStrata](https://github.com/simplexai-labs/PolyStrata)
- [AntigmaLabs/ante](https://github.com/AntigmaLabs/ante)
- [inferstep/ATLAS](https://github.com/inferstep/ATLAS)
- [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense)
- [turboderp-org/exllamav3](https://github.com/turboderp-org/exllamav3)
- [ggml-org/Llama-macOS](https://github.com/ggml-org/Llama-macOS)
- [axoviq-ai/synthadoc](https://github.com/axoviq-ai/synthadoc)
- [webbrain-one/webbrain](https://github.com/webbrain-one/webbrain)
- [Roy3838/Observer](https://github.com/Roy3838/Observer)
- [razzant/ouroboros](https://github.com/razzant/ouroboros)
- [nobodywho-ooo/nobodywho](https://github.com/nobodywho-ooo/nobodywho)
- [siddsachar/row-bot](https://github.com/siddsachar/row-bot)
- [peonist-ai/halogen-flash-server](https://github.com/peonist-ai/halogen-flash-server)
- [autonomous-ai/Personal-AI-Computer](https://github.com/autonomous-ai/Personal-AI-Computer)
- [najmuzzaman-mohammad/gawkbot](https://github.com/najmuzzaman-mohammad/gawkbot)

</details>

### game-development

🟠 **Game development** · Explore a game engine with [`godotengine/godot`](https://github.com/godotengine/godot).

<details>
<summary>Browse 85 source repositories</summary>

- [godotengine/godot](https://github.com/godotengine/godot)
- [bevyengine/bevy](https://github.com/bevyengine/bevy)
- [unity-technologies/ml-agents](https://github.com/unity-technologies/ml-agents)
- [microsoft/AirSim](https://github.com/microsoft/AirSim)
- [carla-simulator/carla](https://github.com/carla-simulator/carla)
- [Farama-Foundation/Gymnasium](https://github.com/Farama-Foundation/Gymnasium)
- [Farama-Foundation/PettingZoo](https://github.com/Farama-Foundation/PettingZoo)
- [DL-RL-Community/rl-baselines3-zoo](https://github.com/DL-RL-Community/rl-baselines3-zoo)
- [DLR-RM/stable-baselines3](https://github.com/DLR-RM/stable-baselines3)
- [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco)
- [google-deepmind/dm_control](https://github.com/google-deepmind/dm_control)
- [bulletphysics/bullet3](https://github.com/bulletphysics/bullet3)
- [IsaacLab/IsaacLab](https://github.com/IsaacLab/IsaacLab)
- [NVIDIA-Omniverse/IsaacGymEnvs](https://github.com/NVIDIA-Omniverse/IsaacGymEnvs)
- [google-deepmind/open_spiel](https://github.com/google-deepmind/open_spiel)
- [openai/gym](https://github.com/openai/gym)
- [openai/baselines](https://github.com/openai/baselines)
- [openai/procgen](https://github.com/openai/procgen)
- [pygame/pygame](https://github.com/pygame/pygame)
- [pygame-community/pygame-ce](https://github.com/pygame-community/pygame-ce)
- [panda3d/panda3d](https://github.com/panda3d/panda3d)
- [renpy/renpy](https://github.com/renpy/renpy)
- [libsdl-org/SDL](https://github.com/libsdl-org/SDL)
- [raylib/raylib](https://github.com/raylib/raylib)
- [cocos2d/cocos2d-x](https://github.com/cocos2d/cocos2d-x)
- [cocos/cocos-engine](https://github.com/cocos/cocos-engine)
- [phaserjs/phaser](https://github.com/phaserjs/phaser)
- [pixijs/pixijs](https://github.com/pixijs/pixijs)
- [babylonjs/babylon.js](https://github.com/babylonjs/babylon.js)
- [mrdoob/three.js](https://github.com/mrdoob/three.js)
- [playcanvas/engine](https://github.com/playcanvas/engine)
- [godotengine/godot-demo-projects](https://github.com/godotengine/godot-demo-projects)
- [blender/blender](https://github.com/blender/blender)
- [godotengine/godot-cpp](https://github.com/godotengine/godot-cpp)
- [godotengine/godot-docs](https://github.com/godotengine/godot-docs)
- [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp)
- [nerfstudio-project/nerfstudio](https://github.com/nerfstudio-project/nerfstudio)
- [graphdeco-inria/gaussian-splatting](https://github.com/graphdeco-inria/gaussian-splatting)
- [ray-project/ray](https://github.com/ray-project/ray)
- [ashawkey/stable-dreamfusion](https://github.com/ashawkey/stable-dreamfusion)
- [TencentARC/InstantMesh](https://github.com/TencentARC/InstantMesh)
- [VAST-AI-Research/TripoSR](https://github.com/VAST-AI-Research/TripoSR)
- [stability-ai/stable-fast-3d](https://github.com/stability-ai/stable-fast-3d)
- [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS)
- [NVlabs/nvdiffrec](https://github.com/NVlabs/nvdiffrec)
- [NVlabs/instant-ngp](https://github.com/NVlabs/instant-ngp)
- [autodesk/arnold-usd](https://github.com/autodesk/arnold-usd)
- [PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD)
- [ocornut/imgui](https://github.com/ocornut/imgui)
- [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)
- [raysan5/raylib](https://github.com/raysan5/raylib)
- [emilk/egui](https://github.com/emilk/egui)
- [4ian/GDevelop](https://github.com/4ian/GDevelop)
- [libgdx/libgdx](https://github.com/libgdx/libgdx)
- [clockworklabs/SpacetimeDB](https://github.com/clockworklabs/SpacetimeDB)
- [lettier/3d-game-shaders-for-beginners](https://github.com/lettier/3d-game-shaders-for-beginners)
- [kitao/pyxel](https://github.com/kitao/pyxel)
- [ellisonleao/magictools](https://github.com/ellisonleao/magictools)
- [aframevr/aframe](https://github.com/aframevr/aframe)
- [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp)
- [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)
- [MonoGame/MonoGame](https://github.com/MonoGame/MonoGame)
- [SFTtech/openage](https://github.com/SFTtech/openage)
- [hajimehoshi/ebiten](https://github.com/hajimehoshi/ebiten)
- [assimp/assimp](https://github.com/assimp/assimp)
- [skypjack/entt](https://github.com/skypjack/entt)
- [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics)
- [mapeditor/tiled](https://github.com/mapeditor/tiled)
- [WhiteTowerAI/ohmygame](https://github.com/WhiteTowerAI/ohmygame)
- [Orama-Interactive/Pixelorama](https://github.com/Orama-Interactive/Pixelorama)
- [Calinou/awesome-godot](https://github.com/Calinou/awesome-godot)
- [flame-engine/flame](https://github.com/flame-engine/flame)
- [ValveSoftware/GameNetworkingSockets](https://github.com/ValveSoftware/GameNetworkingSockets)
- [QianMo/Game-Programmer-Study-Notes](https://github.com/QianMo/Game-Programmer-Study-Notes)
- [o3de/o3de](https://github.com/o3de/o3de)
- [FyroxEngine/Fyrox](https://github.com/FyroxEngine/Fyrox)
- [love2d/love](https://github.com/love2d/love)
- [jynew/jynew](https://github.com/jynew/jynew)
- [SanderMertens/flecs](https://github.com/SanderMertens/flecs)
- [0xFA11/MultiplayerNetworkingResources](https://github.com/0xFA11/MultiplayerNetworkingResources)
- [recastnavigation/recastnavigation](https://github.com/recastnavigation/recastnavigation)
- [PixiEditor/PixiEditor](https://github.com/PixiEditor/PixiEditor)
- [arjun988/blender-skills](https://github.com/arjun988/blender-skills)
- [agmmnn/awesome-blender](https://github.com/agmmnn/awesome-blender)
- [stride3d/stride](https://github.com/stride3d/stride)

</details>

[Back to the setup guide](#first-setup)

## Sources for integration contracts

- GitHub Search API: https://docs.github.com/en/rest/search/search
- Agent Skills format: https://agentskills.io/specification
- Codex MCP: https://learn.chatgpt.com/docs/extend/mcp
- OpenAI docs MCP: https://developers.openai.com/resources/docs-mcp
- Claude Code MCP: https://code.claude.com/docs/en/mcp
- OpenCode skills: https://opencode.ai/docs/skills/
- Gemini MCP: https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md

## Verification

Run these checks in the checkout with Python, Node.js and npm available.

```sh
python -m unittest discover -s tests -v
npm test
npm run check:package
```

The Python suite checks planning, approval, conflict detection, memory and disk limits, rollback, file integrity and both guided paths. The Node tests check the launcher. The package check packs and installs into a temporary directory offline and previews project setup.

For a live client check, open the approved project, start a new session and ask **“Which project lead and specialist would you use to diagnose a failing test? Show the instruction path. Do not edit files.”** Expect Autopilot and systematic debugging. Verify actual behavior on a disposable task before relying on automatic routing. A successful `doctor` file check cannot confirm what a model will invoke.

## Maintainer releases

The [test workflow](.github/workflows/test.yml) defines Linux, macOS and Windows jobs. The [publish workflow](.github/workflows/publish.yml) targets stable GitHub releases in this repository whose tag matches the package version. Ordinary pushes do not publish to npm.

<details>
<summary>Package checks, first publication and subsequent releases</summary>

1. Inspect `package.json`, third-party licenses and distribution rights. This package currently declares `UNLICENSED`. Use a clean checkout with Node 24, npm 11.5.1+ and Python 3.10+.
2. Run the verification commands above, then `npm pack --dry-run --ignore-scripts`. Inspect the contents before any public release.
3. For first publication, confirm ownership and name availability. Use `npm login` and `npm whoami` directly with npm. Only an authorized maintainer intending a public release should run `npm publish --ignore-scripts --access public`.
4. Configure npm trusted publishing for owner `mahmoud20138`, repository `AIStackPilot`, workflow `publish.yml` and no environment. Keep tokens out of the repo.
5. For future releases update the package and plugin manifest versions, review the README counts, pass CI and publish a matching stable tag. Verify the Actions run and `npm view aistackpilot version repository.url` before announcing availability.

</details>

[Back to setup choices](#choose-a-setup-mode)
