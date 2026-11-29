import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import add,search,export
class Tests(unittest.TestCase):
 def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.db=str(Path(self.tmp.name)/"birds.db")
 def tearDown(self): self.tmp.cleanup()
 def sample(self): return dict(observed_on="2026-11-30",common_name="Magpie",scientific_name="Pica pica",count=2,location="Park",latitude=50.8,longitude=4.3,notes="near pond")
 def test_add_and_search(self):
    add(self.db,**self.sample()); self.assertEqual(len(search(self.db,"Pica")),1)
 def test_invalid_count(self):
    x=self.sample(); x["count"]=0
    with self.assertRaises(ValueError): add(self.db,**x)
 def test_coordinate_pair_required(self):
    x=self.sample(); x["longitude"]=None
    with self.assertRaises(ValueError): add(self.db,**x)
 def test_export_fields(self):
    add(self.db,**self.sample()); out=Path(self.tmp.name)/"birds.csv"; export(self.db,out)
    self.assertIn("scientificName",out.read_text()); self.assertIn("Pica pica",out.read_text())
if __name__=="__main__": unittest.main()
