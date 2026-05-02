import unittest
from src.laboratory_engine import LaboratoryEngine
from src.organism import Organism
from src.nodes import SourceNode

class TestSlice4(unittest.TestCase):
    def setUp(self):
        # Create minimal parents
        self.p1 = Organism(SourceNode(1), SourceNode(1), SourceNode(1), "1", "1", "1")
        self.p2 = Organism(SourceNode(2), SourceNode(2), SourceNode(2), "2", "2", "2")
        self.lab = LaboratoryEngine(gene_pool=[self.p1, self.p2])

    def test_crossover(self):
        offspring = self.lab.perform_crossover(self.p1, self.p2)
        self.assertEqual(offspring.lineage_type, "HYBRID")
        self.assertIn("1", offspring.parent_ids)
        self.assertIn("2", offspring.parent_ids)

    def test_permutation(self):
        offspring = self.lab.create_permutation(self.p1, "(S+H)*B")
        self.assertEqual(offspring.lineage_type, "PERMUTATION")
        self.assertEqual(offspring.operator_config, "(S+H)*B")

if __name__ == '__main__':
    unittest.main()
