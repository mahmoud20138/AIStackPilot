"""Project-local skill kit. Writes only into the chosen folder; never edits client settings."""
import hashlib
import json
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / 'catalog' / 'starter.json'
ENTRY = """# AIStackPilot project workflow

For every task in this folder, use the local lead skill at
`.aistackpilot/skills/autopilot/SKILL.md`. Pick one relevant specialist,
verify the result and respect the user's scope. Never enter installation
approvals on the user's behalf. If the lead is already loaded, continue.
"""
CLIENTS = ('AGENTS.md', 'CLAUDE.md', 'GEMINI.md')


def files():
    data = json.loads(SOURCE.read_text(encoding='utf-8'))
    result = {name: ENTRY.encode() for name in CLIENTS}
    for name, body in data.items():
        parts = name.split('/')
        if (any(p in ('', '.', '..') for p in parts) or ':' in name or '\\' in name
                or not (name.endswith(('.md', '.txt')) or name == '.gitignore')):
            raise ValueError('Invalid project resource: ' + name)
        result['.aistackpilot/' + name] = body.encode()
    result['.aistackpilot/.claude-plugin/plugin.json'] = json.dumps({
        'name': 'aistackpilot', 'version': '0.3.0',
        'description': 'Project-local lead and specialist skills'
    }, indent=2).encode()
    return result


def target(root, name):
    path = root / name
    for part in [path, *path.parents]:
        if part.is_symlink() or part.resolve() != part:
            raise ValueError('Linked destination refused: ' + str(part))
    return path


def check(root, data):
    if root == Path.home().resolve() or root == root.parent:
        raise ValueError('Choose a dedicated project folder')
    if root.exists() and not root.is_dir():
        raise ValueError('Project destination must be a directory')
    if (root / 'AGENTS.override.md').exists():
        raise ValueError('Project has AGENTS.override.md')
    for folder in ('.agents/skills', '.claude/skills', '.opencode/skills', '.gemini/skills'):
        for name in data:
            if name.endswith('/SKILL.md'):
                skill = name.split('/')[-2]
                if (root / folder / skill).exists():
                    raise ValueError('Matching native skill in ' + folder + ': ' + skill)
    missing = []
    for name, body in data.items():
        path = target(root, name)
        if not path.exists():
            missing.append(name)
        elif not path.is_file() or path.read_bytes() != body:
            raise ValueError('Existing file differs: ' + str(path))
    return missing


def action(project):
    root = Path(project).expanduser().resolve()
    data = files()
    skills = sorted(n.split('/')[-2] for n in data if n.endswith('/SKILL.md'))
    manifest = {n: hashlib.sha256(b).hexdigest() for n, b in data.items()}
    note = ('Project: ' + str(root) + '. Writes instruction files and .aistackpilot/ skills: '
            + ', '.join(skills) + '. No hooks or global client changes.')
    try:
        missing = check(root, data)
        mode = 'automatic' if missing else 'existing'
    except (ValueError, OSError) as exc:
        mode, missing = 'manual', []
        note += '. Skipped kit: ' + str(exc) + '. Choose another folder or merge manually.'
    return dict(project=str(root), manifest=manifest, create=missing, mode=mode, note=note)


def install(a, result, save):
    root = Path(a['project'])
    current = action(root)
    if any(a[k] != current[k] for k in current) or current['mode'] != 'automatic':
        raise ValueError('Project changed. Replan before installing.')
    data = files()
    result['created_files'] = []
    # Write specialist skills first; activate project instructions last.
    for name in sorted(a['create'], key=lambda n: n in CLIENTS):
        path = target(root, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as f:
            f.write(data[name])
        result['created_files'].append(name)
        save()
    if check(root, data):
        raise ValueError('Project kit incomplete')
    result.update(status='installed', note='Open the folder in your agent: ' + str(root))
