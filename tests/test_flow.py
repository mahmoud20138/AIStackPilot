import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import aiwa


class SetupFlow(unittest.TestCase):
    def test_manual_is_exact_and_reviewed(self):
        profiles = ['software-engineering']
        self.assertEqual(aiwa.setup_ids('manual', profiles, 'base'), [])
        ids = aiwa.setup_ids('manual', profiles, 'base', chosen=['git', 'git'])
        p = aiwa.guided_plan(profiles, 'base', 'manual', ids)
        self.assertEqual([a['id'] for a in p['actions']], ['git'])
        self.assertEqual(p['review_mode'], 'autopilot')
        self.assertTrue(aiwa.validate(p))
        with self.assertRaises(PermissionError):
            aiwa.apply(p, None)

    def test_no_silent_defaults(self):
        for ids in ([], ['unknown-id']):
            with self.assertRaises(ValueError):
                aiwa.guided_plan(['ai-engineering'], 'base', 'manual', ids)

    def test_constrained_hardware(self):
        profiles = ['ai-engineering']
        for ram, disk in [(None, 100), (8, 14), (7, 15), (16, None), (8, 15)]:
            hw = dict(ram_gib=ram, free_disk_gib=disk, gpu=[])
            ids = aiwa.setup_ids('autopilot', profiles, 'pro', hw=hw)
            self.assertIn('autopilot-kit', ids)
            self.assertEqual('python-ai-stack' in ids, (ram, disk) == (8, 15))
            self.assertEqual(any('/' in i for i in ids), (ram, disk) == (8, 15))
            self.assertEqual('qdrant-container' in ids, (ram, disk) == (8, 15))

    def test_both_terminal_paths(self):
        for mode, choice in [('manual','git'),('autopilot','')]:
            with patch('builtins.input', side_effect=[mode,'1','base',choice,'']), patch('builtins.print'):
                plan = aiwa.tui_plan()
            self.assertEqual(plan['start_mode'], mode)
            self.assertEqual(plan['review_mode'], 'autopilot')
            self.assertEqual(plan['level'], 'base')
            self.assertFalse(any(a['kind']=='model' for a in plan['actions']))
            plan['start_mode'] = 'other'
            with self.assertRaises(ValueError):
                aiwa.validate(plan)


    def test_tui_edits_both_directions(self):
        profiles=['ai-engineering']
        rows=[x for x in aiwa.tools()+aiwa.catalog() if 'core' in x['categories'] or set(x['categories']) & set(profiles)]
        added=next(i for i,x in enumerate(rows,1) if x['id']=='model-evaluation-stack')
        with patch('builtins.input',side_effect=['autopilot','1','base',f'-1,+{added}','']), patch('builtins.print'):
            p=aiwa.tui_plan()
        self.assertNotIn('autopilot-kit',[a['id'] for a in p['actions']])
        self.assertIn('model-evaluation-stack',[a['id'] for a in p['actions']])
