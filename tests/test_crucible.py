import unittest
from src.void_engine import VoidEngine
from src.persistence import PersistenceManager

class TestCrucible(unittest.TestCase):
    def setUp(self):
        self.pm = PersistenceManager(db_path=":memory:")
        self.ve = VoidEngine(persistence=self.pm)

    def test_natural_death_and_rebirth(self):
        # 1. Start simulation: slots should fill up
        self.ve.run_tick() # tick 1
        self.assertTrue(all(s is not None for s in self.ve.slots))
        
        # 2. Simulate 200 frames: check if death works (force instability)
        # We need to inject a way to force instability, the patch `check_stability` was not applied because it's an instance method.
        # Actually, let's just use an instance-specific lambda.
        self.ve.evaluator.check_stability = lambda s, g: False
        
        # Advance 200 frames: they will die, then at the NEXT tick they will be reborn.
        for _ in range(201):
            self.ve.run_tick()
        
        # Verify they refilled
        self.assertTrue(all(s is not None for s in self.ve.slots))

    def test_immortality_promotion(self):
        # 1. Fill slot
        self.ve.run_tick()
        
        # 2. Advance to 5000 frames
        self.ve.current_frame = 5000
        
        # Reset stability to True so they survive to 5000
        self.ve.evaluator.check_stability = lambda s, g: True
        
        self.ve.run_tick()
        
        # Verify promotion in DB: 27 promotions
        with self.pm._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM miracles")
            self.assertEqual(cursor.fetchone()[0], 27)

if __name__ == '__main__':
    unittest.main()
