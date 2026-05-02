import sys
import os
import torch

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.nodes import SourceNode, ModifierNode
from src.intelligence import IntelligenceManager, NeuralMutator

def test_neural_components():
    print("Testing Neural Optimization Components...")
    
    # Check if torch is available
    print(f"PyTorch Version: {torch.__version__}")
    
    intel = IntelligenceManager(embedding_dim=16)
    
    # 1. Test Synergy Prediction
    s = ModifierNode('sin', SourceNode('x'))
    h = ModifierNode('cos', SourceNode('t'))
    b = SourceNode(0.5)
    
    prediction = intel.predict_synergy(s, h, b)
    print(f"Initial synergy prediction: {prediction:.4f}")
    assert 0 <= prediction <= 1.0
    
    # 2. Test Training
    # Create mock history: (S, H, B, fitness)
    history = [(s, h, b, 0.9) for _ in range(10)]
    loss = intel.train_on_history(history)
    print(f"Training loss: {loss:.6f}")
    assert loss >= 0
    
    new_prediction = intel.predict_synergy(s, h, b)
    print(f"Post-training synergy prediction: {new_prediction:.4f}")
    
    # 3. Test Neural Mutator
    const_node = SourceNode(1.0)
    NeuralMutator.optimize_constants(const_node, learning_rate=1.0)
    print(f"Original constant: 1.0, Mutated: {const_node.value:.4f}")
    assert const_node.value != 1.0

    print("✓ Neural Components Passed")

if __name__ == "__main__":
    try:
        test_neural_components()
        print("\nSlice 6 Verification Successful!")
    except Exception as e:
        print(f"\nTest Failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
