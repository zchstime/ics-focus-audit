import unittest
from datetime import datetime
from ics_focus_audit.__main__ import analyze
class Tests(unittest.TestCase):
 def test_load_and_gaps(self):
  items=[{"start":datetime(2026,1,1,9),"end":datetime(2026,1,1,9,30)},{"start":datetime(2026,1,1,11),"end":datetime(2026,1,1,12)}]
  result=analyze(items); self.assertEqual(result["minutes"],90); self.assertEqual(result["focus_gaps"],1)
if __name__=="__main__": unittest.main()
