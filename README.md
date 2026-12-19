# AIStackPilot

A small, approval-gated installer for the best AI-agent plugins. One curated catalog, one review step, one local dashboard. Python 3.10+ and the standard library only.

## Install

Choose one method. All three use the latest code from this repository’s `main` branch and require Python 3.10+. Opening the dashboard leaves plugin installation pending your approval.

### npm · Windows, macOS or Linux

Requires Node.js 18+ and npm. This installs the `aistackpilot` command globally from GitHub.

```sh
npm install -g --ignore-scripts --allow-remote=root https://codeload.github.com/mahmoud20138/AIStackPilot/tar.gz/refs/heads/main
aistackpilot web
```

### curl · macOS or Linux

Uses curl and tar. Run in a directory where you want to keep the new `AIStackPilot` folder.

```sh
mkdir AIStackPilot &&
cd AIStackPilot &&
curl -fsSL https://codeload.github.com/mahmoud20138/AIStackPilot/tar.gz/refs/heads/main -o source.tar.gz &&
tar -xzf source.tar.gz --strip-components=1 &&
python3 scripts/aiwa.py web
```

### irm · Windows PowerShell

Uses `Invoke-RestMethod` (`irm`) and the Python launcher. Run in a directory where you want to keep the new `AIStackPilot` folder.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $dir = New-Item -ItemType Directory -Path ./AIStackPilot
    $zip = Join-Path $dir.FullName source.zip
    irm https://codeload.github.com/mahmoud20138/AIStackPilot/zip/refs/heads/main -OutFile $zip
    Expand-Archive -LiteralPath $zip -DestinationPath $dir.FullName
    py -3 ./AIStackPilot/AIStackPilot-main/scripts/aiwa.py web
}
```

To reopen the dashboard, run `aistackpilot web` for npm or repeat the Python command from the same working directory for curl or PowerShell.

## What changed

The previous version shipped 102 recipes, 1,000 unverified repository candidates, 11 profiles, four levels, model downloads and four CLI surfaces. This version keeps only the useful part: a short list of proven agent plugins, a plain checklist, and a human approval gate.

| | Before | Now |
|---|---|---|
| Catalog | 102 recipes + 1,000 repositories | 14 curated plugins in `catalog/plugins.json` |
| Setup choices | Manual/Autopilot × 11 profiles × 4 levels | Pick plugins, set a project folder, review |
| Interfaces | Dashboard, TUI, 24 CLI commands | Dashboard + 8 CLI commands |
| Extras | Models, vendor keys, source bundles, live discovery | Removed |

## The curated plugins

| Group | Plugins |
|---|---|
| Foundation | `git`, `node` |
| Agent CLI | `codex-cli`, `claude-code`, `opencode`, `gemini-cli` |
| Skills | `workstation-skill` (this skill), `autopilot-kit` (project-local lead + 5 specialists) |
| Skill packs | `superpowers`, `ecc` (Everything Claude Code), `anthropics-skills` |
| MCP | `mcp-context7`, `mcp-openai-docs`, `mcp-playwright` |

"Best" means small, widely used, and reviewable: native or npm installs with scripts disabled, configuration exports that stay inactive, and no repository code or model weights. The MCP entries are exports, not activated servers.

The three skill packs are **review-only**: they export the official install steps as files. Their installers use interactive wizards that change client settings and hooks, so this tool never runs them for you. Open the exported `README.md`, check it against the upstream repository, and run the steps yourself in the client you use.

## Quick start from a source checkout

```sh
# 1. See what is already on this PC
python3 scripts/aiwa.py scan        # Windows: py -3 scripts/aiwa.py scan

# 2. Open the local dashboard (no account, no cloud)
python3 scripts/aiwa.py web
```

In the dashboard, check the plugins you want, optionally set an absolute project folder for the skill kit, then click **Review exact plan**. Read every command and file write. Type the displayed `INSTALL <code>` yourself and click **Approve & install**. Use **Check workstation** afterwards.

Prefer the terminal:

```sh
python3 scripts/aiwa.py list                       # show the curated plugins
python3 scripts/aiwa.py plan --include git codex-cli autopilot-kit --project /abs/my-project
python3 scripts/aiwa.py checklist aiwa-plan.json  # print the same checklist again
python3 scripts/aiwa.py apply aiwa-plan.json      # asks for the approval phrase
python3 scripts/aiwa.py doctor                    # report what actually ran
```

`plan` only writes a JSON file. Nothing is installed until `apply` is approved. `doctor` reports completed, failed and unverified actions; it does not claim the vendors' tools work end to end.

## Add the skill to your agent

The skill is named `ai-workstation-architect` and contains this short workflow. Choose one client:

```sh
python3 scripts/aiwa.py install-skill codex     # or claude, opencode, gemini
```

Alternatively, with the third-party [Skills CLI](https://github.com/vercel-labs/skills): `npx skills add mahmoud20138/AIStackPilot -g`. Both require your own confirmation; existing skill folders are never overwritten.

## Project skill kit

Selecting `autopilot-kit` with a project folder writes `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` and `.aistackpilot/` into that folder. The lead skill routes to five small specialists: project memo, preplanning, systematic debugging, project review and verification. No hooks, no global client edits and no background processes. Differing target files, a client override or a same-named native skill cause the kit to be skipped rather than overwritten. Keep `.aistackpilot/local/` private.

## Safety rules

- The plan code changes if any selection or detected executable changes; approval must be repeated.
- Commands are rebuilt from the bundled catalog at validation time, so a saved plan cannot carry arbitrary commands.
- No curl-to-shell, sudo, source clones, model pulls, API keys in plans, or automatic MCP activation.
- Agent CLIs install globally with `--ignore-scripts`. Vendor login and licensing remain your own steps.
- MCP and skill exports are files for review; enabling a server or skill is a separate client action.
- `apply` needs a real interactive approval. The agent must never type the phrase for you.

## Development

```sh
python3 -m unittest discover -s tests -v
npm test
npm run check:package
```

The package uses no install lifecycle scripts. `docs/RELEASING.md` covers publication. The project is currently `UNLICENSED`; bundled third-party attribution lives in `catalog/starter.json` under `NOTICE.md`.
