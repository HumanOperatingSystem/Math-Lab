import unittest
import numpy as np
import os
from src.nodes import Node
from src.organism import Organism
from src.persistence import PersistenceManager

class MockNode(Node):
    def evaluate(self, x, y, z, t):
        return x + y + z
    def to_dict(self):
        return {"type": "MockNode"}
    @classmethod
    def from_dict(cls, data):
        return cls()

class TestSlice1(unittest.TestCase):
    def setUp(self):
        # Use in-memory DB for tests
        self.pm = PersistenceManager(db_path=":memory:")
        self.s = MockNode()
        self.h = MockNode()
        self.b = MockNode()

    def tearDown(self):
        pass

    def test_dynamic_operator(self):
        # Default config
        org1 = Organism(self.s, self.h, self.b, 1, 1, 1, operator_config="(S*H)+B")
        val1 = org1.evaluate(np.array([1]), np.array([1]), np.array([1]), 0)
        # S=3, H=3, B=3 -> (3*3)+3 = 12
        self.assertEqual(val1[0], 12)

        # Custom config
        org2 = Organism(self.s, self.h, self.b, 1, 1, 1, operator_config="(S+H)*B")
        val2 = org2.evaluate(np.array([1]), np.array([1]), np.array([1]), 0)
        # S=3, H=3, B=3 -> (3+3)*3 = 18
        self.assertEqual(val2[0], 18)

    def test_persistence_lineage(self):
        # Save miracle
        self.pm.save_miracle(1, 2, 3, "HYBRID", [10, 11], "test meta")
        
        # Verify stored data
        with self.pm._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT lineage_type, parent_ids FROM miracles WHERE skeleton_id=1")
            row = cursor.fetchone()
            self.assertEqual(row[0], "HYBRID")
            self.assertEqual(row[1], "[10, 11]")

if __name__ == '__main__':
    unittest.main()
