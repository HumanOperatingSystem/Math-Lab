import unittest
import json
from src.pantheon_engine import PantheonEngine
from src.persistence import PersistenceManager
from src.void_engine import VoidEngine

class TestSlice3(unittest.TestCase):
    def setUp(self):
        self.pm = PersistenceManager(db_path=":memory:")
        self.ve = VoidEngine(persistence=self.pm)
        self.pe = PantheonEngine(persistence=self.pm)

    def test_pantheon_archive(self):
        # 1. Discover a VOID organism
        self.ve.force_tick()
        
        # 2. Refresh Pantheon and check if it's there
        self.pe.refresh_archive()
        champions = self.pe.get_gene_pool()
        
        self.assertEqual(len(champions), 1)
        self.assertEqual(champions[0].lineage_type, "VOID")

if __name__ == '__main__':
    unittest.main()
