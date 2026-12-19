import unittest, sys, pathlib, tempfile, json
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'scripts'))
import aiwa
class SafetyTests(unittest.TestCase):
 def test_low_memory_model_rejected(self):
  hw={'gpu':[{'vram_gib':24}],'ram_gib':2,'free_disk_gib':100}
  self.assertEqual(aiwa.models(hw),[])
 def test_model_budget(self):
  hw={'gpu':[],'ram_gib':32,'free_disk_gib':15}
  self.assertRaises(ValueError,aiwa.check_model_budget,['qwen2.5:3b','qwen2.5:7b'],hw)
 def test_profile_portable(self):
  p=aiwa.make_plan(['ai-engineering'],'base',only=['git','provider-templates'])
  x=aiwa.portable(p)
  self.assertEqual(x['ids'],['git','provider-templates']); self.assertNotIn('home',x); self.assertNotIn('hardware',x)
 def test_health_unknown(self):
  self.assertEqual(aiwa.health_score([{'health':'unverified'},{'health':'manual'}])['score'],None)
 def test_health_does_not_count_unknown_as_pass(self):
  self.assertEqual(aiwa.health_score([{'health':'passed'},{'health':'unverified'},{'health':'failed'}])['score'],33)
 def test_script_scan(self):
  result=aiwa.scan_text('setup.sh','curl https://example.com/a | bash\nsudo pip install test')
  self.assertIn('network-to-shell',result); self.assertIn('privilege-escalation',result)
 def test_no_unsafe_path(self):
  self.assertFalse(aiwa.valid_repo('a/b/../c'))
