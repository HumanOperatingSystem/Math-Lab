import unittest
from src.evolution import GrammarGuidedGenerator

class TestHeuristicGenerator(unittest.TestCase):
    def setUp(self):
        self.generator = GrammarGuidedGenerator(min_depth=5)

    def test_skeleton_constraint(self):
        print("Running Skeleton test...")
        node = self.generator.generate('SKELETON')
        # Structure check: (base + (t*t)) where base is (sqr(x) + (sqr(y) + sqr(z)))
        base = node.left
        self.assertEqual(base.left.op, 'sqr')
        self.assertEqual(base.right.left.op, 'sqr')
        self.assertEqual(base.right.right.op, 'sqr')
        print("Skeleton test passed.")

    def test_heart_constraint(self):
        print("Running Heart test...")
        node = self.generator.generate('HEART')
        self.assertIn(node.op, ['sin', 'cos'])
        print("Heart test passed.")

    def test_brain_constraint(self):
        print("Running Brain test...")
        node = self.generator.generate('BRAIN')
        self.assertEqual(node.op, 'mul')
        print("Brain test passed.")

if __name__ == '__main__':
    unittest.main()
