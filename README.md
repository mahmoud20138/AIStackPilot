# AIStackPilot

A small, approval-gated installer for the best AI-agent plugins. One curated catalog, one review step, one local dashboard. The installer uses Python 3.10+ and its standard library.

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

## Automatic setup

Choose plugins and review the plan once. After you approve it, AIStackPilot installs prerequisites first, copies skills, then registers MCP servers with Codex. Restart Codex to discover the changes. Complete any vendor login yourself.

```mermaid
flowchart TD
    A[Select plugins] --> B[Detect tools and add dependencies]
    B --> C{Approve the plan?}
    C -->|No| D[Stop without installing]
    C -->|Yes| E[Install missing tools and agent CLIs]
    E --> F[Install selected skills and project files]
    F --> G[Register selected MCP servers]
    G --> H[Check results with doctor]
```

### Where plugins go

| Selection | What happens after approval |
|---|---|
| Git and Node.js | Uses winget, Homebrew or apt where available. Linux Node installation also requests npm. |
| Codex, Claude Code, OpenCode and Gemini CLI | Installs missing commands globally with npm. Sign in through the chosen CLI. |
| Workstation skill | Copies AIStackPilot into `~/.agents/skills/ai-workstation-architect`. |
| Superpowers, ECC and Anthropic Skills | Downloads a pinned GitHub archive, checks SHA-256 and copies top-level skill folders to `~/.agents/skills/`. Existing names are skipped. |
| Project kit | Writes instructions and six skills in your chosen project. |
| Context7 and OpenAI Docs | Registers remote endpoints with Codex and checks the server list. |
| Playwright | Registers a local MCP command. On first launch, npx downloads and runs `@playwright/mcp@latest` without prompting. |

```mermaid
pie showData
    title Skill folders in the pinned packs before conflict checks
    "Superpowers" : 15
    "ECC" : 329
    "Anthropic Skills" : 19
```

Skill packs can change agent behavior across projects and include scripts. Review the sources in [the catalog](catalog/plugins.json) before approving. Only skill folders are installed. Vendor hooks, memory services and pack-specific dependencies are outside this setup.

**For other clients**, clear the automatic setup checkbox or use `plan --export-only`. This exports the workstation skill, pack instructions and MCP snippets under `~/.aiwa/exports/`. Selected CLI installs and project files still apply.

If npm is missing from an existing Node installation, install npm and generate a new plan. If a package manager needs permission or a new terminal to refresh PATH, resolve that first and rerun. Existing MCP names are preserved. For Context7 authentication, run `codex mcp login aiwa-context7` if prompted. Registration alone does not verify a live connection.

## Quick start from a source checkout

```sh
# 1. See what is already on this PC
python3 scripts/aiwa.py scan        # Windows: py -3 scripts/aiwa.py scan

# 2. Open the local dashboard (no account, no cloud)
python3 scripts/aiwa.py web
```

In the dashboard, check the plugins you want, optionally set an absolute project folder for the skill kit, then click **Review exact plan**. Read every command and file write. Type the displayed `INSTALL <code>` yourself and click **Approve, install & set up**. Use **Check workstation** afterwards.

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
- No curl-to-shell, sudo, source clones, model pulls, API keys in plans, or automatic vendor sign-in.
- Agent CLIs install globally with `--ignore-scripts`. Vendor login and licensing remain your own steps.
- Automatic setup changes user-level skills and Codex server registrations. Review those destinations carefully.
- `apply` needs a real interactive approval. The agent must never type the phrase for you.

## Development

```sh
python3 -m unittest discover -s tests -v
npm test
npm run check:package
```

The package uses no install lifecycle scripts. `docs/RELEASING.md` covers publication. The project is currently `UNLICENSED`; bundled third-party attribution lives in `catalog/starter.json` under `NOTICE.md`.
