import sys
import os
import numpy as np

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.persistence import PersistenceManager
from src.registry import ModuleRegistry
from src.evaluator import NodeEvaluator
from src.nodes import SourceNode, ModifierNode
from src.integration import IntegrationManager
from src.organism import Organism

def test_integration_synthesis():
    print("Testing Organism Synthesis & Macro Fitness...")
    db_path = "tests/test_integration.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    
    pm = PersistenceManager(db_path=db_path)
    registry = ModuleRegistry(persistence=pm)
    evaluator = NodeEvaluator()
    
    # 1. Setup mock modules in DB
    s_node = ModifierNode('sin', SourceNode('x'))
    h_node = ModifierNode('cos', SourceNode('t'))
    b_node = SourceNode(0.1)
    
    registry.register_module(s_node, "SKELETON", fitness=0.9, generation=1)
    registry.register_module(h_node, "HEART", fitness=0.9, generation=1)
    registry.register_module(b_node, "BRAIN", fitness=0.9, generation=1)
    
    # 2. Test IntegrationManager
    im = IntegrationManager(registry, evaluator)
    im.refresh_combinations()
    assert len(im.combination_queue) == 1
    
    organism = im.get_next_organism()
    assert isinstance(organism, Organism)
    
    # 3. Test Tick Processing
    grid = evaluator.create_grid(res=5)
    
    # Simulate some ticks
    for t in range(10):
        im.process_tick(organism, grid, t=t*0.1)
        
    assert organism.survival_ticks == 10
    assert organism.fitness > 0
    
    # 4. Test Miracle Promotion (Manually lower threshold for test)
    im.MIRACLE_THRESHOLD = 0.1
    im.LIFE_SURVIVAL_GOAL = 15
    
    for t in range(10, 20):
        im.process_tick(organism, grid, t=t*0.1)
        if not organism.is_active: break
        
    assert not organism.is_active
    assert organism.survival_ticks >= 15
    
    # Verify DB entry for Miracle
    with pm._get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM miracles")
        assert cursor.fetchone()[0] == 1, "Miracle not archived in DB"

    print("✓ Integration Synthesis Passed")

if __name__ == "__main__":
    try:
        test_integration_synthesis()
        print("\nSlice 4 Verification Successful!")
    except Exception as e:
        print(f"\nTest Failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        if os.path.exists("tests/test_integration.db"):
            os.remove("tests/test_integration.db")
