import unittest
import os
from src.void_engine import VoidEngine
from src.persistence import PersistenceManager

class TestSlice2(unittest.TestCase):
    def setUp(self):
        # Use in-memory DB for tests
        self.pm = PersistenceManager(db_path=":memory:")
        self.ve = VoidEngine(persistence=self.pm)

    def test_void_discovery(self):
        # Force one discovery promotion
        self.ve.force_tick()
        
        # Check if modules were saved
        with self.pm._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM modules")
            count = cursor.fetchone()[0]
            self.assertGreater(count, 0)
            
            cursor.execute("SELECT lineage_type FROM miracles")
            row = cursor.fetchone()
            if row:
                self.assertEqual(row[0], "VOID")

if __name__ == '__main__':
    unittest.main()
