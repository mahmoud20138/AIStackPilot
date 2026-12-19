#!/usr/bin/env python3
"""AIStackPilot: a small, approval-gated installer for curated AI-agent plugins.

Python 3.10+, standard library only. No repository clones, model downloads,
shell pipelines or unattended approvals.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import secrets
import shutil
import subprocess
import sys
from pathlib import Path

import starter
import setup_plugins

ROOT = Path(__file__).resolve().parents[1]
HOME = Path(os.environ.get('AIWA_HOME', str(Path.home() / '.aiwa'))).expanduser().resolve()
CATALOG = ROOT / 'catalog' / 'plugins.json'
DEFAULT = ['git', 'node', 'autopilot-kit', 'workstation-skill', 'mcp-context7']
SKILL_CLIENTS = {'codex': '.agents/skills', 'claude': '.claude/skills',
                 'opencode': '.config/opencode/skills', 'gemini': '.gemini/skills'}
SECRET_KEYS = {'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY',
               'OPENROUTER_API_KEY', 'HF_TOKEN', 'GH_TOKEN', 'GITHUB_TOKEN', 'AWS_SECRET_ACCESS_KEY',
               'AWS_SESSION_TOKEN', 'AZURE_OPENAI_API_KEY'}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    temp.replace(path)


def plugins():
    return read_json(CATALOG)


def plugin_map():
    return {p['id']: p for p in plugins()}


def hardware():
    """Read-only local facts used for detection and the plan record."""
    found = {name: bool(shutil.which(name)) for name in
             ('git', 'node', 'npm', 'code', 'codex', 'claude', 'opencode', 'gemini',
              'winget', 'brew', 'apt-get')}
    try:
        disk = round(shutil.disk_usage(Path.home()).free / 1024 ** 3, 1)
    except OSError:
        disk = None
    ram = None
    try:
        system = platform.system()
        if system == 'Linux':
            ram = round(int(Path('/proc/meminfo').read_text().split('MemTotal:')[1].split()[0]) / 1024 ** 2, 1)
        elif system == 'Darwin':
            ram = round(int(probe(['sysctl', '-n', 'hw.memsize'])) / 1024 ** 3, 1)
        elif system == 'Windows':
            import ctypes
            class Mem(ctypes.Structure):
                _fields_ = [('length', ctypes.c_ulong), ('load', ctypes.c_ulong),
                            *[(n, ctypes.c_ulonglong) for n in
                              ('total', 'avail', 'page', 'availpage', 'virtual', 'availvirtual', 'extended')]]
            m = Mem()
            m.length = ctypes.sizeof(m)
            ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            ram = round(m.total / 1024 ** 3, 1)
    except (ValueError, OSError, IndexError, AttributeError):
        pass
    return {'os': platform.system(), 'arch': platform.machine(), 'ram_gib': ram,
            'free_disk_gib': disk, 'executables': found}


def safe_run(args, **kwargs):
    args = [str(x) for x in args]
    return subprocess.run([shutil.which(args[0]) or args[0], *args[1:]], shell=False, **kwargs)


def probe(args):
    try:
        result = safe_run(args, capture_output=True, text=True, timeout=4)
        return result.stdout.strip() if result.returncode == 0 else ''
    except (OSError, subprocess.TimeoutExpired):
        return ''


def native_command(p, hw):
    exe = hw['executables']
    if hw['os'] == 'Windows' and exe.get('winget') and p.get('winget'):
        return ['winget', 'install', '--id', p['winget'], '--exact', '--source', 'winget']
    if hw['os'] == 'Darwin' and exe.get('brew'):
        if p.get('brew_cask'):
            return ['brew', 'install', '--cask', p['brew_cask']]
        if p.get('brew'):
            return ['brew', 'install', p['brew']]
    if hw['os'] == 'Linux' and exe.get('apt-get') and p.get('apt'):
        return ['apt-get', 'install', '-y', p['apt']] + (['npm'] if p['id'] == 'node' else [])
    return None


def action_for(p, hw, project=None, setup=True):
    """Build an action from catalog data only; never from a saved plan's commands."""
    kind = p['kind']
    a = {'id': p['id'], 'kind': kind, 'group': p.get('group', ''), 'mode': 'automatic',
         'commands': [], 'note': p.get('summary', '')}
    if kind == 'native':
        cmd = native_command(p, hw)
        a['commands'] = [cmd] if cmd else []
        a['exe'] = p['exe']
        if hw['executables'].get(p['exe']):
            a.update(mode='existing', note='Already detected; left unchanged.')
        elif not cmd:
            a.update(mode='manual', note='No supported package manager here. Use the vendor installer.')
        else:
            a['note'] += ' System package manager may ask for permission; no elevation is forced.'
    elif kind == 'npm':
        a['exe'] = p['exe']
        a['url'] = p.get('url')
        if hw['executables'].get(p['exe']):
            a.update(mode='existing', note='Already detected; left unchanged.')
        elif not hw['executables'].get('npm') and not (setup and not hw['executables'].get('node') and native_command(plugin_map()['node'], hw)):
            a.update(mode='manual', note='npm is not on PATH. Install Node.js first.')
        else:
            a['commands'] = [['npm', 'install', '-g', '--ignore-scripts', p['package']]]
            a['note'] += ' Global npm install with lifecycle scripts disabled; vendor login may still be needed.'
    elif kind == 'starter':
        a.update(starter.action(project or os.environ.get('AIWA_PROJECT') or HOME / 'AIStackPilot-project'))
        a['group'] = p.get('group', '')
        a['summary'] = p.get('summary', '')
    elif kind == 'skill':
        a.update(mode='configuration-only', note='Exports a portable skill folder; no client settings are changed.')
    elif kind == 'reference':
        a.update(mode='configuration-only', note='Exports the official install steps for you to review and run in your own client.',
                 url=p.get('url'), steps=p.get('steps', []))
    elif kind == 'mcp':
        a.update(mode='configuration-only', note='Exports disabled client snippets; no server is activated.',
                 url=p.get('url'), command=p.get('command'), args=p.get('args', []))
    else:
        raise ValueError('Unknown plugin kind: ' + kind)
    if setup and kind in ('skill', 'reference', 'mcp'):
        setup_plugins.configure(a, p)
    return a


def digest(p):
    body = {k: v for k, v in p.items() if k != 'digest'}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(',', ':'),
                                     ensure_ascii=False).encode()).hexdigest()


def make_plan(ids=None, project=None, setup=True):
    ids = list(dict.fromkeys(ids if ids is not None else DEFAULT))
    project = str(Path(project).expanduser()) if project else None
    table = plugin_map()
    if not ids:
        raise ValueError('Select at least one plugin')
    unknown = [i for i in ids if i not in table]
    if unknown:
        raise ValueError('Unknown plugin: ' + ', '.join(unknown))
    hw = hardware()
    if setup:
        if any(table[i]['kind'] == 'mcp' for i in ids) and not hw['executables'].get('codex'):
            if 'codex-cli' not in ids:
                ids.append('codex-cli')
        if any(table[i]['kind'] == 'npm' for i in ids) and not hw['executables'].get('npm') and 'node' not in ids:
            ids.append('node')
        ids.sort(key=lambda i: {'native': 0, 'npm': 1, 'mcp': 3}.get(table[i]['kind'], 2))
    actions = [action_for(table[i], hw, project, setup) for i in ids]
    p = {'schema': 3, 'setup': setup, 'created': dt.datetime.now(dt.timezone.utc).isoformat(), 'home': str(HOME),
         'project': project, 'plugins': ids, 'hardware': hw, 'actions': actions,
         'warning': ('Versions are floating unless pinned by the vendor. Package managers can add '
                     'transitive dependencies. Review global skills and MCP registrations before approving. '
                     'A detected executable is not a functional test.')}
    p['digest'] = digest(p)
    return p


def validate(p):
    if p.get('schema') != 3 or p.get('digest') != digest(p) or p.get('home') != str(HOME):
        raise ValueError('Plan changed, is invalid, or belongs to a different AIWA home')
    if p['hardware']['os'] != platform.system() or p['hardware']['arch'] != platform.machine():
        raise ValueError('Plan belongs to a different platform')
    table = plugin_map()
    if type(p['setup']) is not bool or p['plugins'] != [a['id'] for a in p['actions']]:
        raise ValueError('Invalid setup plan')
    seen = set()
    for a in p['actions']:
        i = a['id']
        if i in seen or i not in table:
            raise ValueError('Duplicate or unknown plugin in plan: ' + i)
        seen.add(i)
        expected = action_for(table[i], p['hardware'], a.get('project'), p['setup'])
        if a != expected:
            raise ValueError('Plugin or destination changed. Regenerate the plan: ' + i)
    return True


def checklist(p):
    lines = ['AIStackPilot reviewed plan',
             ', '.join(p['plugins']) + ' | ' + len(p['actions']).__str__() + ' plugins | ' +
             p['hardware']['os'], p['warning'], '']
    for n, a in enumerate(p['actions'], 1):
        lines.append('[x] %2d. %s [%s]' % (n, a['id'], a['mode']))
        if a.get('note'):
            lines.append('    ' + a['note'])
        if a['mode'] == 'automatic':
            for cmd in a['commands']:
                lines.append('    ' + json.dumps(cmd, ensure_ascii=False))
        if a.get('create'):
            for name in a['create']:
                lines.append('    Write: ' + str(Path(a['project']) / name))
        if a['mode'] == 'configuration-only':
            name = 'ai-workstation-architect/' if a['kind'] == 'skill' else a['id'] + '.json'
            lines.append('    Export: ' + str(HOME / 'exports' / 'RUN_ID' / a['id'] / name))
        if a.get('url'):
            lines.append('    ' + a['url'])
        if a.get('steps'):
            for step in a.get('steps', []):
                lines.append('    Step: ' + step)
    lines += ['', 'Plan SHA256: ' + p['digest'],
              'Checked means proposed, not installed. Nothing runs before approval.']
    return '\n'.join(lines) + '\n'


def show_plan(p):
    print(checklist(p), end='')


def approve(p):
    validate(p)
    if not sys.stdin.isatty():
        raise PermissionError('Installation requires an interactive human approval. Use the dashboard.')
    show_plan(p)
    phrase = 'INSTALL ' + p['digest'][:12]
    return p['digest'] if input('Type ' + phrase + ' to approve: ') == phrase else None


def state():
    return read_json(HOME / 'state.json') if (HOME / 'state.json').exists() else {'runs': []}


def clean_env():
    return {k: v for k, v in os.environ.items() if k not in SECRET_KEYS}


def config_action(a, dest):
    dest.mkdir(parents=True, exist_ok=True)
    if a['kind'] == 'skill':
        target = dest / 'ai-workstation-architect'
        target.mkdir(exist_ok=False)
        for name in ('SKILL.md', 'README.md', 'scripts', 'catalog'):
            src = ROOT / name
            if src.is_dir():
                shutil.copytree(src, target / name, ignore=shutil.ignore_patterns('__pycache__'))
            else:
                shutil.copy2(src, target / name)
        return
    if a['kind'] == 'reference':
        write_json(dest / (a['id'] + '.json'), {
            'name': a['id'], 'url': a.get('url'), 'steps': a.get('steps', []),
            'note': 'Official steps only. AIStackPilot did not run these; review and run them yourself.'})
        lines = ['# ' + a['id'], '', a.get('note', ''), '',
                 'Source: ' + str(a.get('url')), '', '## Reviewed install steps', '']
        lines += ['%d. %s' % (n, step) for n, step in enumerate(a.get('steps', []), 1)]
        lines += ['', 'AIStackPilot did not run any of these steps. Run them yourself after review.']
        (dest / 'README.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
        return
    name = a['id'].removeprefix('mcp-')
    if a.get('url'):
        spec = {'type': 'http', 'url': a['url']}
        opencode = {'type': 'remote', 'url': a['url'], 'enabled': False}
        codex = ['codex', 'mcp', 'add', 'aiwa-' + name, '--url', a['url']]
    else:
        spec = {'command': a['command'], 'args': a['args']}
        opencode = {'type': 'local', 'command': [a['command'], *a['args']], 'enabled': False}
        codex = ['codex', 'mcp', 'add', 'aiwa-' + name, '--', a['command'], *a['args']]
    write_json(dest / (a['id'] + '.json'), {
        'claude_or_generic': {'mcpServers': {name: spec}},
        'opencode': {'mcp': {name: opencode}},
        'codex_command': codex,
        'note': 'Review trust and scope before applying. Disabled by this export.'})


def apply(p, approval, emit=print):
    validate(p)
    if not approval or not secrets.compare_digest(approval, p['digest']):
        raise PermissionError('Exact plan not approved')
    HOME.mkdir(parents=True, exist_ok=True)
    lock = HOME / 'install.lock'
    try:
        lock.mkdir()
    except FileExistsError:
        raise RuntimeError('Another operation or stale lock exists: ' + str(lock))
    try:
        s = state()
        run = {'id': dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + secrets.token_hex(3),
               'plan': p, 'results': []}
        s['runs'].append(run)
        write_json(HOME / 'state.json', s)
        export_root = HOME / 'exports' / run['id']
        for a in p['actions']:
            result = {'id': a['id'], 'status': 'pending'}
            run['results'].append(result)
            write_json(HOME / 'state.json', s)
            emit('[' + a['id'] + '] ' + a['mode'])
            try:
                if a['mode'] in ('manual', 'existing'):
                    result['status'] = a['mode']
                elif a['kind'] == 'starter':
                    starter.install(a, result, lambda: write_json(HOME / 'state.json', s))
                elif a['mode'] == 'configuration-only':
                    config_action(a, export_root / a['id'])
                    result['status'] = 'exported'
                elif a['kind'] == 'reference':
                    result.update(setup_plugins.install_pack(a))
                elif a['kind'] == 'skill':
                    dest = Path(a['destination'])
                    if os.path.lexists(dest / 'ai-workstation-architect'):
                        result.update(status='existing', note='Existing skill preserved')
                    else:
                        config_action(a, dest)
                        result.update(status='installed', note='Restart Codex to discover the skill')
                elif a['kind'] == 'mcp':
                    result.update(setup_plugins.register(a, safe_run, clean_env()))
                else:
                    for cmd in a['commands']:
                        safe_run(cmd, check=True, timeout=1800, env=clean_env())
                    result['status'] = 'command-completed'
                    result['note'] = 'Command succeeded. Use doctor and a vendor smoke test.'
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                result.update(status='failed', note=str(exc)[:500])
            write_json(HOME / 'state.json', s)
            emit('  ' + result['status'] + ' ' + result.get('note', ''))
        return run
    finally:
        lock.rmdir()


def health_score(results):
    eligible = [r for r in results if r['status'] not in ('manual', 'existing')]
    failed = sum(r['status'] == 'failed' for r in eligible)
    done = sum(r['status'] in ('command-completed', 'exported', 'installed') for r in eligible)
    return {'score': round(100 * done / len(eligible)) if eligible else None,
            'completed': done, 'failed': failed, 'unverified': len(eligible) - done - failed,
            'note': 'Command and file checks only; not end-to-end validation.'}


def doctor():
    s = state()
    last = s['runs'][-1] if s['runs'] else None
    return {'hardware': hardware(),
            'last_run': None if not last else {'id': last['id'], 'results': last['results'],
                                               'health': health_score(last['results'])},
            'note': 'Restart and check each client to confirm skill or MCP activation.'}


def install_skill(client):
    if client not in SKILL_CLIENTS:
        raise ValueError('Unknown client')
    dest = Path.home() / SKILL_CLIENTS[client] / 'ai-workstation-architect'
    print('Copy skill to', dest)
    if dest.exists():
        raise ValueError('Skill already exists; back it up before replacing')
    if not sys.stdin.isatty() or input('Type INSTALL SKILL: ') != 'INSTALL SKILL':
        raise PermissionError('Not approved')
    dest.mkdir(parents=True)
    for name in ('SKILL.md', 'README.md', 'scripts', 'catalog'):
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, dest / name, ignore=shutil.ignore_patterns('__pycache__'))
        else:
            shutil.copy2(src, dest / name)
    print('Skill copied. Restart the client and verify discovery.')


def cli():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('scan', help='Show detected platform and executables')
    p = sub.add_parser('list', help='List the curated plugins')
    p.add_argument('--json', action='store_true')
    p = sub.add_parser('plan', help='Write a reviewable plan (no installation)')
    p.add_argument('--export-only', action='store_true', help='Export skill packs, skill and MCP settings instead of activating them')
    p.add_argument('--include', nargs='+', help='Plugin IDs; defaults to a small recommended set')
    p.add_argument('--project', help='Absolute project folder for autopilot-kit')
    p.add_argument('--out', default='aiwa-plan.json')
    p = sub.add_parser('checklist', help='Print a saved plan as text')
    p.add_argument('plan')
    p.add_argument('--out')
    p = sub.add_parser('apply', help='Install an approved plan after human confirmation')
    p.add_argument('plan')
    p = sub.add_parser('doctor', help='Check the last run and detected tools')
    p = sub.add_parser('install-skill', help='Copy this skill into a supported agent client')
    p.add_argument('client', choices=sorted(SKILL_CLIENTS))
    sub.add_parser('web', help='Open the local dashboard')
    a = ap.parse_args()

    if a.cmd == 'scan':
        print(json.dumps(hardware(), indent=2))
    elif a.cmd == 'list':
        if a.json:
            print(json.dumps(plugins(), indent=2))
        else:
            for p in plugins():
                print('%-18s %-16s %s' % (p['id'], p['kind'], p['summary']))
    elif a.cmd == 'plan':
        if a.project and not Path(a.project).expanduser().is_absolute():
            raise ValueError('Use an absolute project path')
        p = make_plan(a.include, a.project, not a.export_only)
        write_json(a.out, p)
        show_plan(p)
        print('Saved', a.out)
    elif a.cmd == 'checklist':
        p = read_json(a.plan)
        validate(p)
        text = checklist(p)
        if a.out:
            Path(a.out).write_text(text, encoding='utf-8')
            print('Saved', a.out)
        else:
            print(text, end='')
    elif a.cmd == 'apply':
        p = read_json(a.plan)
        run = apply(p, approve(p))
        print(json.dumps(run['results'], indent=2))
        return int(any(r['status'] == 'failed' for r in run['results']))
    elif a.cmd == 'doctor':
        print(json.dumps(doctor(), indent=2))
    elif a.cmd == 'install-skill':
        install_skill(a.client)
    elif a.cmd == 'web':
        from dashboard import serve
        serve()
    return 0


if __name__ == '__main__':
    try:
        sys.exit(cli())
    except (ValueError, PermissionError, RuntimeError, OSError, KeyError,
            subprocess.SubprocessError) as exc:
        print('AIStackPilot:', exc, file=sys.stderr)
        sys.exit(2)
