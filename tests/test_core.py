import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import brief
class ContentStudioTests(unittest.TestCase):
 def test_brief_key_points(self):
  r=brief("First point. Second point. Third point."); self.assertEqual(len(r["key_points"]),3)
 def test_empty_source(self): self.assertEqual(brief("")["word_count"],0)
 def test_word_count(self): self.assertEqual(brief("one two three")["word_count"],3)
