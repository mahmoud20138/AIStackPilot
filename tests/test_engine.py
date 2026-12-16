import unittest, tempfile, pathlib, sys, json
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
import aiwa
class EngineTests(unittest.TestCase):
    def test_catalog(self):
        repos=aiwa.catalog(); self.assertEqual(len(repos),1000); self.assertEqual(len({x['id'].lower() for x in repos}),1000)
    def test_levels(self):
        p=['ai-engineering']; self.assertEqual([aiwa.LIMITS[x] for x in ['base','mid','pro','pro-max']],[20,50,100,400]); self.assertTrue(all('ai-engineering' in x['categories'] for x in aiwa.select(p,'base') if x['kind']=='repository'))
    def test_expansion(self):
        self.assertEqual(len(aiwa.tools()),102)
        for profile in aiwa.PROFILES:
            self.assertGreaterEqual(sum(profile in x['categories'] for x in aiwa.catalog()),85)
            self.assertGreaterEqual(len(aiwa.select([profile],'pro-max')),100)
        self.assertEqual(len(aiwa.select(aiwa.PROFILES,'pro-max')),400)
    def test_checklist_exact(self):
        p=aiwa.make_plan(['software-engineering'],'base',only=['git','autopilot-kit','mcp-context7'],project=pathlib.Path(tempfile.gettempdir())/'aiwa-checklist-test')
        checked=aiwa.checklist(p)
        for a in p['actions']:
            self.assertIn(a['id'],checked)
        self.assertIn('SKILL.md',checked)
        self.assertIn('mcp-context7.json',checked)
        self.assertEqual(checked.count('[x]'),3)
        q=aiwa.make_plan(['software-engineering'],'base',only=['git'])
        self.assertNotIn('mcp-context7',aiwa.checklist(q))
        self.assertNotEqual(p['digest'],q['digest'])
        with self.assertRaises(PermissionError): aiwa.apply(q,p['digest'])
    def test_tamper(self):
        plan=aiwa.make_plan(['ai-engineering'],'base',[],[],False); plan['level']='mid'
        with self.assertRaises(ValueError): aiwa.validate(plan)
    def test_bad_repo(self):
        for s in ['../x','https://evil.org/a/b','a/b;rm','a/..','-a/b']:
            self.assertFalse(aiwa.valid_repo(s))
    def test_approval(self):
        plan=aiwa.make_plan(['ai-engineering'],'base',[],[],False)
        with self.assertRaises(PermissionError): aiwa.apply(plan,None)
    def test_source_only(self):
        plan=aiwa.make_plan(['ai-engineering'],'base',[],[],False)
        self.assertTrue(all(a['kind']!='repository' or a['mode']=='source-only' for a in plan['actions']))
    def test_offline_missing(self):
        self.assertRaises(ValueError,aiwa.offline_file,pathlib.Path('/nonexistent'),{'id':'a/b','kind':'repository'}, {})
    def test_provider_keys_not_disclosed(self):
        with patch.dict('os.environ',{'OPENAI_API_KEY':'fake-secret-value'}):
            p=aiwa.providers(); self.assertNotIn('fake-secret-value',json.dumps(p))
if __name__=='__main__': unittest.main()
