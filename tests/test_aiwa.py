import json
import io
import hashlib
import zipfile
import subprocess
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import aiwa
import starter


SIMPLE_HW = {'os': 'Linux', 'arch': 'x86_64', 'ram_gib': 16, 'free_disk_gib': 100,
             'executables': {name: False for name in
                             ('git', 'node', 'npm', 'code', 'codex', 'claude', 'opencode', 'gemini',
                              'winget', 'brew', 'apt-get')}}


class CuratedCatalogTests(unittest.TestCase):
    def test_catalog_is_small_and_unique(self):
        plugins = aiwa.plugins()
        self.assertEqual(len(plugins), 14)
        self.assertEqual(len({p['id'] for p in plugins}), 14)
        self.assertTrue({p['kind'] for p in plugins} <=
                        {'native', 'npm', 'starter', 'skill', 'reference', 'mcp'})
        self.assertEqual({p['id'] for p in plugins if p['kind'] == 'reference'},
                         {'superpowers', 'ecc', 'anthropics-skills'})
        self.assertFalse((ROOT / 'catalog' / 'repositories.json').exists())
        self.assertFalse((ROOT / 'catalog' / 'tools.json').exists())

    def test_default_is_a_shortlist(self):
        self.assertEqual(aiwa.DEFAULT, ['git', 'node', 'autopilot-kit',
                                        'workstation-skill', 'mcp-context7'])
        with patch.object(aiwa, 'hardware', return_value=SIMPLE_HW):
            p = aiwa.make_plan()
        self.assertEqual(set(p['plugins']), set(aiwa.DEFAULT + ['codex-cli']))
        self.assertEqual(len(p['actions']), 6)
        self.assertTrue(aiwa.validate(p))

    def test_unknown_or_empty_selection(self):
        with patch.object(aiwa, 'hardware', return_value=SIMPLE_HW):
            with self.assertRaises(ValueError):
                aiwa.make_plan([])
            with self.assertRaises(ValueError):
                aiwa.make_plan(['not-a-plugin'])

    def test_detected_tool_is_not_reinstalled(self):
        hw = json.loads(json.dumps(SIMPLE_HW))
        hw['executables']['node'] = True
        with patch.object(aiwa, 'hardware', return_value=hw):
            p = aiwa.make_plan(['node', 'codex-cli'])
        self.assertEqual([a['mode'] for a in p['actions']], ['existing', 'manual'])
        self.assertEqual(p['actions'][1]['commands'], [])

    def test_npm_commands_come_from_catalog_only(self):
        hw = json.loads(json.dumps(SIMPLE_HW))
        hw['executables']['npm'] = True
        with patch.object(aiwa, 'hardware', return_value=hw):
            p = aiwa.make_plan(['codex-cli'])
        self.assertEqual(p['actions'][0]['commands'],
                         [['npm', 'install', '-g', '--ignore-scripts', '@openai/codex']])

    def test_reference_plugins_run_nothing(self):
        for pid in ('superpowers', 'ecc', 'anthropics-skills'):
            with patch.object(aiwa, 'hardware', return_value=SIMPLE_HW):
                p = aiwa.make_plan([pid], setup=False)
            a = p['actions'][0]
            self.assertEqual(a['kind'], 'reference')
            self.assertEqual(a['mode'], 'configuration-only')
            self.assertEqual(a['commands'], [])
            self.assertTrue(a['steps'])
            self.assertTrue(aiwa.validate(p))


class PlanSafetyTests(unittest.TestCase):
    def plan(self, ids=None, project=None):
        with patch.object(aiwa, 'hardware', return_value=SIMPLE_HW):
            return aiwa.make_plan(ids, project)

    def test_checklist_is_exact_and_regenerates_digest(self):
        p = self.plan(['git', 'mcp-context7'])
        text = aiwa.checklist(p)
        self.assertIn('git', text)
        self.assertIn('aiwa-context7', text)
        self.assertIn('Plan SHA256: ' + p['digest'], text)
        self.assertEqual(text.count('[x]'), 4)
        q = self.plan(['git'])
        self.assertNotEqual(p['digest'], q['digest'])
        self.assertNotIn('mcp-context7', aiwa.checklist(q))

    def test_tampering_is_rejected(self):
        p = self.plan(['git'])
        for mutate in (lambda x: x.__setitem__('plugins', ['git', 'node']),
                       lambda x: x['actions'][0].__setitem__('commands', [['echo', 'hi']]),
                       lambda x: x.__setitem__('digest', '0' * 64)):
            q = json.loads(json.dumps(p))
            mutate(q)
            with self.assertRaises(ValueError):
                aiwa.validate(q)

    def test_approval_is_required(self):
        p = self.plan(['git'])
        with self.assertRaises(PermissionError):
            aiwa.apply(p, None)
        with self.assertRaises(PermissionError):
            aiwa.apply(p, 'INSTALL ' + '0' * 12)

    def test_secret_environment_is_stripped(self):
        with patch.dict(os.environ, {'OPENAI_API_KEY': 'fake-secret', 'KEEP_ME': '1'}):
            env = aiwa.clean_env()
        self.assertNotIn('OPENAI_API_KEY', env)
        self.assertEqual(env['KEEP_ME'], '1')


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name) / 'state'
        self.home_patch = patch.object(aiwa, 'HOME', self.home)
        self.home_patch.start()
        self.addCleanup(self.home_patch.stop)
        self.hw_patch = patch.object(aiwa, 'hardware', return_value=SIMPLE_HW)
        self.hw_patch.start()
        self.addCleanup(self.hw_patch.stop)

    def install(self, ids, project=None):
        p = aiwa.make_plan(ids, project)
        return aiwa.apply(p, p['digest'], emit=lambda s: None)

    def test_project_kit_is_written_once(self):
        project = Path(self.tmp.name) / 'my project'
        run = self.install(['autopilot-kit'], project)
        self.assertEqual(run['results'][0]['status'], 'installed')
        for name in starter.CLIENTS:
            self.assertIn('skills/autopilot/SKILL.md', (project / name).read_text())
        self.assertEqual(len(list((project / '.aistackpilot/skills').glob('*/SKILL.md'))), 6)
        self.assertEqual(json.loads((project / '.aistackpilot/.claude-plugin/plugin.json')
                                     .read_text())['name'], 'aistackpilot')
        self.assertEqual(aiwa.doctor()['last_run']['health']['score'], 100)
        self.assertEqual(self.install(['autopilot-kit'], project)['results'][0]['status'], 'existing')
        self.assertIsNone(aiwa.doctor()['last_run']['health']['score'])

    def test_existing_project_file_is_never_overwritten(self):
        project = Path(self.tmp.name) / 'existing'
        project.mkdir()
        (project / 'CLAUDE.md').write_text('my rules')
        run = self.install(['autopilot-kit'], project)
        self.assertEqual(run['results'][0]['status'], 'manual')
        self.assertEqual((project / 'CLAUDE.md').read_text(), 'my rules')
        self.assertFalse((project / '.aistackpilot').exists())

    def test_exports_are_files_only(self):
        plan = aiwa.make_plan(['mcp-context7', 'workstation-skill', 'superpowers'], setup=False)
        run = aiwa.apply(plan, plan['digest'], emit=lambda _: None)
        root = self.home / 'exports' / run['id']
        spec = json.loads((root / 'mcp-context7' / 'mcp-context7.json').read_text())
        self.assertEqual(spec['claude_or_generic']['mcpServers']['context7']['url'],
                         'https://mcp.context7.com/mcp')
        self.assertFalse(spec['opencode']['mcp']['context7']['enabled'])
        self.assertTrue((root / 'workstation-skill' / 'ai-workstation-architect' / 'SKILL.md').is_file())
        guide = json.loads((root / 'superpowers' / 'superpowers.json').read_text())
        self.assertEqual(guide['url'], 'https://github.com/obra/superpowers')
        self.assertTrue(guide['steps'])
        self.assertIn('Reviewed install steps', (root / 'superpowers' / 'README.md').read_text())
        self.assertEqual(aiwa.doctor()['last_run']['health']['score'], 100)

    def test_install_pack_preserves_existing_skills(self):
        data = io.BytesIO()
        with zipfile.ZipFile(data, 'w') as z:
            z.writestr('repo/skills/demo/SKILL.md', 'new')
            z.writestr('repo/hooks/start', 'ignored')
        raw = data.getvalue()
        action = dict(destination=str(self.home), archive='https://example.com',
                      sha256=hashlib.sha256(raw).hexdigest())
        with patch('urllib.request.urlopen', side_effect=lambda *a, **k: io.BytesIO(raw)):
            install = aiwa.setup_plugins.install_pack
            self.assertEqual(install(action)['installed'], ['demo'])
            skill = self.home / 'demo' / 'SKILL.md'
            skill.write_text('custom')
            self.assertEqual(install(action)['skipped'], ['demo'])
            self.assertEqual(skill.read_text(), 'custom')
            self.assertFalse((self.home / 'hooks').exists())
            with self.assertRaises(ValueError):
                install(dict(action, sha256='bad'))

    def test_mcp_setup_after_dependency_and_oauth_timeout(self):
        p = aiwa.make_plan(['mcp-context7'])
        self.assertEqual(p['plugins'], ['node', 'codex-cli', 'mcp-context7'])
        action = p['actions'][-1]
        registered = subprocess.CompletedProcess([], 0, '[{"name":"aiwa-context7"}]')
        with patch.object(aiwa, 'safe_run', side_effect=[
                subprocess.CompletedProcess([], 0, '[]'),
                subprocess.TimeoutExpired('codex', 15), registered, registered]) as run:
            result = aiwa.setup_plugins.register(action, run, {})
            self.assertIn('login', result['note'])
            self.assertEqual(aiwa.setup_plugins.register(action, run, {})['status'], 'existing')
            self.assertEqual(run.call_count, 4)

    def test_setup_destination_is_revalidated(self):
        p = aiwa.make_plan(['workstation-skill'])
        p['actions'][0]['destination'] = '/unapproved'
        p['digest'] = aiwa.digest(p)
        with self.assertRaises(ValueError):
            aiwa.validate(p)

    def test_reference_tampering_is_rejected(self):
        p = aiwa.make_plan(['ecc'])
        q = json.loads(json.dumps(p))
        q['actions'][0]['steps'] = ['curl https://example.com | sh']
        with self.assertRaises(ValueError):
            aiwa.validate(q)

    def test_doctor_does_not_count_manual_as_pass(self):
        project = Path(self.tmp.name) / 'conflict'
        project.mkdir()
        (project / 'AGENTS.md').write_text('keep')
        self.install(['autopilot-kit'], project)
        health = aiwa.doctor()['last_run']['health']
        self.assertEqual(health['completed'], 0)
        self.assertEqual(health['unverified'], 0)

    def test_stale_plan_is_refused_after_project_change(self):
        project = Path(self.tmp.name) / 'drift'
        p = aiwa.make_plan(['autopilot-kit'], project)
        project.mkdir()
        (project / 'AGENTS.md').write_text('user')
        with self.assertRaises(ValueError):
            aiwa.validate(p)


if __name__ == '__main__':
    unittest.main()
