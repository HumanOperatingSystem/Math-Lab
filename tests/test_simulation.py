import sys
import os
import numpy as np

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.nodes import SourceNode, ModifierNode, OperatorNode
from src.evaluator import NodeEvaluator
from src.node_factory import NodeFactory

def test_ast_evaluation():
    print("Testing AST Evaluation: sin(x*t) + cos(y)")
    
    # Build tree: add(sin(mul(x, t)), cos(y))
    x_node = SourceNode('x')
    t_node = SourceNode('t')
    y_node = SourceNode('y')
    
    mul_node = OperatorNode('mul', x_node, t_node)
    sin_node = ModifierNode('sin', mul_node)
    cos_node = ModifierNode('cos', y_node)
    
    root = OperatorNode('add', sin_node, cos_node)
    
    evaluator = NodeEvaluator()
    grid = evaluator.create_grid(res=5) # Small grid for testing
    
    # Evaluate at t=0
    res_t0 = evaluator.evaluate(root, grid, t=0.0)
    # sin(x*0) + cos(y) = sin(0) + cos(y) = 0 + cos(y)
    expected_t0 = np.cos(grid[1])
    assert np.allclose(res_t0, expected_t0), "Evaluation at t=0 failed"
    
    # Evaluate at t=1
    res_t1 = evaluator.evaluate(root, grid, t=1.0)
    expected_t1 = np.sin(grid[0]) + np.cos(grid[1])
    assert np.allclose(res_t1, expected_t1), "Evaluation at t=1 failed"
    
    print("✓ AST Evaluation Passed")
    return root, grid

def test_stability_filter(root, grid):
    print("Testing Stability Filter...")
    evaluator = NodeEvaluator()
    
    # The current tree sin(x*t) + cos(y) should be stable
    is_stable = evaluator.check_stability(root, grid)
    assert is_stable, "Stable tree marked as unstable"
    
    # Test Zero-Signal (Unstable)
    zero_node = SourceNode(0.0)
    assert not evaluator.check_stability(zero_node, grid), "Zero signal should be unstable"
    
    # Test NaN/Inf (Unstable)
    # div(1, 0) handled by our evaluator returns 0, but let's try exp(1000)
    inf_node = ModifierNode('exp', SourceNode(1000.0))
    assert not evaluator.check_stability(inf_node, grid), "Infinite signal should be unstable"
    
    # Test No Metabolic Activity (Unstable)
    # cos(y) doesn't change with t
    static_node = ModifierNode('cos', SourceNode('y'))
    assert not evaluator.check_stability(static_node, grid), "Static signal should be metabolic-unstable"
    
    print("✓ Stability Filter Passed")

def test_serialization(root):
    print("Testing Serialization...")
    data = root.to_dict()
    reconstructed = NodeFactory.from_dict(data)
    
    # Check if type and values match (basic check)
    assert reconstructed.__class__ == root.__class__
    assert reconstructed.op == root.op
    
    # Re-serialize to compare JSON
    assert root.to_dict() == reconstructed.to_dict(), "Serialization round-trip failed"
    print("✓ Serialization Passed")

if __name__ == "__main__":
    try:
        root, grid = test_ast_evaluation()
        test_stability_filter(root, grid)
        test_serialization(root)
        print("\nAll Slice 1 Tests Passed Successfully!")
    except Exception as e:
        print(f"\nTest Failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
