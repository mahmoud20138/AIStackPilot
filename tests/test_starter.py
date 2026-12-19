import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import aiwa
import starter


class StarterTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / 'sample project'
        home = patch.object(aiwa, 'HOME', self.root.parent / 'state')
        home.start()
        self.addCleanup(home.stop)

    def plan(self):
        return aiwa.make_plan(['mcp-agents'], 'base', only=['autopilot-kit'],
                              project=self.root, offline=True)

    def install(self):
        p = self.plan()
        with patch.object(aiwa, 'hardware', return_value=p['hardware']), patch.object(aiwa, 'safe_run', side_effect=AssertionError):
            return aiwa.apply(p, p['digest'], emit=lambda s: None)

    def test_profiles(self):
        for profile in aiwa.PROFILES:
            for level, cap in aiwa.LIMITS.items():
                ids = [x['id'] for x in aiwa.select([profile], level)]
                self.assertEqual(len(ids), len(set(ids)))
                self.assertLessEqual(len(ids), cap)
                self.assertTrue({'autopilot-kit', 'mcp-openai-docs', 'mcp-context7',
                                 'mcp-playwright'} <= set(ids))
        p = aiwa.make_plan(['ai-engineering'], 'base', exclude=['autopilot-kit'])
        self.assertNotIn('starter', [x['kind'] for x in p['actions']])

    def test_project_and_routing(self):
        result = self.install()['results'][0]
        self.assertEqual(result['status'], 'installed')
        for f in starter.CLIENTS:
            self.assertIn('skills/autopilot/SKILL.md', (self.root/f).read_text())
        kit = self.root / '.aistackpilot'
        lead = (kit/'skills/autopilot/SKILL.md').read_text(encoding='utf8')
        self.assertEqual(json.loads((kit/'.claude-plugin/plugin.json').read_text())['name'], 'aistackpilot')
        paths = list((kit/'skills').glob('*/SKILL.md'))
        self.assertEqual(len(paths), 11)
        for skill in paths:
            name = skill.parent.name
            self.assertIn('name: '+name, skill.read_text(encoding='utf8').split('---')[1])
            self.assertIn(name, lead.lower())
        self.assertEqual(self.install()['results'][0]['status'], 'existing')
        self.assertEqual(aiwa.doctor()['last_run']['health']['score'], 100)

    def test_conflicts(self):
        self.root.mkdir()
        f = self.root/'CLAUDE.md'
        f.write_text('user rules')
        self.assertEqual(self.install()['results'][0]['status'], 'manual')
        self.assertEqual(f.read_text(), 'user rules')
        self.assertFalse((self.root/'.aistackpilot').exists())
        f.unlink()
        (self.root/'.agents/skills/autopilot').mkdir(parents=True)
        self.assertEqual(self.plan()['actions'][0]['mode'], 'manual')

    def test_approval_and_drift(self):
        p = self.plan()
        with self.assertRaises(PermissionError):
            aiwa.apply(p, None)
        self.assertFalse(self.root.exists())
        self.root.mkdir()
        (self.root/'AGENTS.md').write_text('user')
        with self.assertRaises(ValueError):
            aiwa.validate(p)

    def test_rollback_preserves_user_files(self):
        run = self.install()
        f = self.root/'CLAUDE.md'
        f.write_text('modified')
        memo = self.root/'.aistackpilot/local/MEMORY.md'
        memo.parent.mkdir()
        memo.write_text('keep')
        self.assertEqual(aiwa.doctor()['last_run']['health']['failed'], 1)
        with patch('sys.stdin.isatty', return_value=True), patch('builtins.input',
                return_value='ROLLBACK '+run['id']), patch('builtins.print'):
            aiwa.rollback(run['id'])
        self.assertEqual(memo.read_text(), 'keep')
        self.assertEqual(f.read_text(), 'modified')
        self.assertFalse((self.root/'AGENTS.md').exists())

    def test_path_escape(self):
        self.root.mkdir()
        try:
            (self.root/'.aistackpilot').symlink_to(self.root.parent, target_is_directory=True)
        except OSError:
            self.skipTest('symlink unavailable')
        self.assertEqual(self.plan()['actions'][0]['mode'], 'manual')
