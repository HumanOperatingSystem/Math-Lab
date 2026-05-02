import sys
import os
import sqlite3

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.persistence import PersistenceManager
from src.registry import ModuleRegistry
from src.simulation import SimulationEngine

def test_evolutionary_loop():
    print("Testing Evolutionary Loop (Headless)...")
    db_path = "tests/test_evolution.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    
    pm = PersistenceManager(db_path=db_path)
    registry = ModuleRegistry(persistence=pm)
    engine = SimulationEngine(registry=registry, population_size=9)
    
    # Run a small number of generations
    engine.run_headless(num_generations=20)
    
    # Verify that modules were registered
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM modules")
        count = cursor.fetchone()[0]
        print(f"Registered {count} high-fitness modules.")
        assert count > 0, "No modules registered during evolution"
        
        cursor.execute("SELECT MAX(fitness_score) FROM modules")
        max_fitness = cursor.fetchone()[0]
        print(f"Max fitness achieved: {max_fitness:.4f}")
        assert max_fitness > 0, "Fitness scoring failed"

    print("✓ Evolutionary Loop Passed")

if __name__ == "__main__":
    try:
        test_evolutionary_loop()
        print("\nSlice 3 Verification Successful!")
    except Exception as e:
        print(f"\nTest Failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        if os.path.exists("tests/test_evolution.db"):
            os.remove("tests/test_evolution.db")
