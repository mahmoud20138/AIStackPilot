"""Install pinned skill directories and register MCP servers with Codex."""
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import urllib.request
import zipfile


def configure(a, plugin):
    if a['kind'] == 'mcp':
        name = 'aiwa-' + a['id'].removeprefix('mcp-')
        args = ['--url', a['url']] if a['url'] else ['--', a['command'], '-y', *a['args']]
        a.update(mode='automatic', commands=[['codex', 'mcp', 'list', '--json'],
                                             ['codex', 'mcp', 'add', name, *args]],
                 note='Register in Codex. Preserve existing names. Local servers run on client startup.')
        return
    dest = Path.home() / '.agents' / 'skills'
    a.update(mode='automatic', destination=str(dest),
             note=f'Install into {dest}. Preserve existing folders. Restart Codex to discover skills.')
    if a['kind'] == 'reference':
        a.pop('steps')
        a.update(archive=plugin['archive'], sha256=plugin['sha256'])
        a['note'] += f" Download {a['archive']} and install {plugin['count']} skill folders. No hooks."
    else:
        a['note'] += ' Folder: ai-workstation-architect.'


def install_pack(a):
    limit = 80 * 1024 * 1024
    with urllib.request.urlopen(a['archive'], timeout=90) as response:
        data = response.read(limit + 1)
    if len(data) > limit or hashlib.sha256(data).hexdigest() != a['sha256']:
        raise ValueError('Skill archive checksum mismatch')
    dest = Path(a['destination'])
    dest.mkdir(parents=True, exist_ok=True)
    installed, skipped = [], []
    with zipfile.ZipFile(io.BytesIO(data)) as archive, tempfile.TemporaryDirectory() as tmp:
        for item in archive.infolist():
            parts = item.filename.split('/')
            if item.is_dir() or len(parts) < 4 or parts[1] != 'skills':
                continue
            if any(x in ('', '.', '..') or ':' in x or '\\' in x for x in parts):
                raise ValueError('Invalid archive path')
            path = Path(tmp).joinpath(*parts[2:])
            path.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(item) as src, path.open('xb') as out:
                shutil.copyfileobj(src, out)
        for skill in sorted(Path(tmp).glob('*/SKILL.md')):
            folder = dest / skill.parent.name
            if os.path.lexists(folder):
                skipped.append(folder.name)
                continue
            shutil.copytree(skill.parent, folder)
            installed.append(folder.name)
    if not installed and not skipped:
        raise ValueError('No skill folders found')
    return dict(status='installed' if installed else 'existing', installed=installed,
                skipped=skipped, note=f'{len(installed)} installed, {len(skipped)} preserved')


def register(a, run, env):
    inspect, add = a['commands']
    def servers():
        rows = json.loads(run(inspect, check=True, timeout=30, capture_output=True,
                              text=True, env=env).stdout)
        return {row['name']: row for row in rows}
    name = add[3]
    if name in servers():
        return dict(status='existing', note=name + ' already registered, left unchanged')
    note = name + ' registered in Codex'
    try:
        run(add, check=True, timeout=15, env=env, capture_output=True)
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
        # Some versions start OAuth after committing the registration.
        note += '. Check authentication with codex mcp login ' + name
    if name not in servers():
        raise ValueError('Registration could not be verified')
    return dict(status='installed', note=note)
