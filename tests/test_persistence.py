import sys
import os
import json
import sqlite3

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.nodes import SourceNode, ModifierNode
from src.persistence import PersistenceManager
from src.registry import ModuleRegistry

def test_persistence_basics():
    print("Testing Persistence Basics...")
    db_path = "tests/test_persistence.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    
    pm = PersistenceManager(db_path=db_path)
    registry = ModuleRegistry(persistence=pm)
    
    # 1. Save and retrieve a module
    node = ModifierNode('sin', SourceNode('x'))
    registry.register_module(node, "SKELETON", fitness=0.95, generation=1)
    
    champions = registry.get_champions("SKELETON")
    assert len(champions) == 1, "Failed to retrieve champion"
    retrieved_node, fitness, db_id = champions[0]
    
    assert retrieved_node.to_dict() == node.to_dict(), "Tree JSON mismatch"
    assert fitness == 0.95, "Fitness mismatch"
    assert retrieved_node.id == node.id, "UUID mismatch"
    
    print("✓ Persistence Basics Passed")
    return registry, db_id

def test_combination_tracking(registry, db_id):
    print("Testing Combination Tracking & FIFO...")
    
    # Log a combination
    registry.log_evaluation(db_id, db_id, db_id, fitness=0.8, is_miracle=True)
    
    # Verify miracle entry
    with registry.persistence._get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM miracles")
        assert cursor.fetchone()[0] == 1, "Miracle not saved"
        
        cursor.execute("SELECT COUNT(*) FROM combinations_log")
        assert cursor.fetchone()[0] == 1, "Combination not logged"

    # Test FIFO Policy (with smaller limit for testing)
    fifo_db = "tests/test_fifo.db"
    if os.path.exists(fifo_db):
        os.remove(fifo_db)
    
    pm_small = PersistenceManager(db_path=fifo_db)
    pm_small.COMBINATIONS_LIMIT = 5
    
    for i in range(10):
        pm_small.log_combination(f"hash_{i}", 0.5, False)
        
    with sqlite3.connect(fifo_db) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM combinations_log")
        count = cursor.fetchone()[0]
        assert count == 5, f"FIFO failed, expected 5 entries, got {count}"
        
        cursor.execute("SELECT combination_hash FROM combinations_log ORDER BY id ASC LIMIT 1")
        oldest = cursor.fetchone()[0]
        assert oldest == "hash_5", f"FIFO failed to purge oldest, found {oldest}"

    print("✓ Combination Tracking & FIFO Passed")

if __name__ == "__main__":
    try:
        registry, db_id = test_persistence_basics()
        test_combination_tracking(registry, db_id)
        print("\nAll Slice 2 Tests Passed Successfully!")
    except Exception as e:
        print(f"\nTest Failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Give a small delay if needed, or just be careful
        import gc
        gc.collect() # Try to force cleanup of any dangling connections
        for f in ["tests/test_persistence.db", "tests/test_fifo.db"]:
            try:
                if os.path.exists(f):
                    os.remove(f)
            except:
                pass # Ignore cleanup errors in tests
