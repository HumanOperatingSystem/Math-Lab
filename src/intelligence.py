import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import json
from typing import List, Dict, Any, Tuple
from .nodes import Node, SourceNode, ModifierNode, OperatorNode
from .node_factory import NodeFactory

class MetaNN(nn.Module):
    """Simple Feed-Forward network for predicting Synergy/Fitness."""
    def __init__(self, input_dim: int = 128, hidden_dim: int = 64):
        super(MetaNN, self).__init__()
        self.network = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        return self.network(x)

class IntelligenceManager:
    """Handles neural-assisted mutation and predictive synthesis."""
    
    def __init__(self, embedding_dim: int = 128):
        self.embedding_dim = embedding_dim
        self.synergy_predictor = MetaNN(input_dim=embedding_dim * 3)
        self.optimizer = optim.Adam(self.synergy_predictor.parameters(), lr=0.001)
        self.criterion = nn.MSELoss()

    def _embed_tree(self, node: Node) -> torch.Tensor:
        """
        Generates a fixed-size embedding for an AST.
        Simple implementation: Hash-based or structural encoding.
        For now: A deterministic random projection based on the serialized tree.
        """
        tree_str = json.dumps(node.to_dict())
        # Use a stable seed for the hash to ensure same tree = same embedding
        seed = int(np.abs(hash(tree_str)) % (2**32))
        np.random.seed(seed)
        return torch.from_numpy(np.random.randn(self.embedding_dim)).float()

    def predict_synergy(self, s_node: Node, h_node: Node, b_node: Node) -> float:
        """Predicts the macro-fitness of a combination."""
        self.synergy_predictor.eval()
        with torch.no_grad():
            s_emb = self._embed_tree(s_node)
            h_emb = self._embed_tree(h_node)
            b_emb = self._embed_tree(b_node)
            combined = torch.cat([s_emb, h_emb, b_emb])
            prediction = self.synergy_predictor(combined.unsqueeze(0))
            return float(prediction.item())

    def train_on_history(self, history: List[Tuple[Node, Node, Node, float]]):
        """Trains the Meta-NN on historical macro-fitness results."""
        if not history: return
        
        self.synergy_predictor.train()
        inputs = []
        targets = []
        
        for s, h, b, fitness in history:
            s_emb = self._embed_tree(s)
            h_emb = self._embed_tree(h)
            b_emb = self._embed_tree(b)
            inputs.append(torch.cat([s_emb, h_emb, b_emb]))
            targets.append(torch.tensor([fitness]).float())
            
        inputs = torch.stack(inputs)
        targets = torch.stack(targets)
        
        self.optimizer.zero_grad()
        outputs = self.synergy_predictor(inputs)
        loss = self.criterion(outputs, targets)
        loss.backward()
        self.optimizer.step()
        
        return loss.item()

class NeuralMutator:
    """Uses parametric gradients (or random shifts) to optimize constants."""
    
    @staticmethod
    def optimize_constants(node: Node, learning_rate: float = 0.05):
        """Recursively shifts numerical constants in the tree."""
        if isinstance(node, SourceNode):
            if isinstance(node.value, (int, float)):
                # Apply a 'neural' shift (simulated gradient descent)
                shift = np.random.normal(0, learning_rate)
                node.value += shift
        elif isinstance(node, ModifierNode):
            NeuralMutator.optimize_constants(node.child, learning_rate)
        elif isinstance(node, OperatorNode):
            NeuralMutator.optimize_constants(node.left, learning_rate)
            NeuralMutator.optimize_constants(node.right, learning_rate)
        return node
