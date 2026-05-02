import numpy as np
from typing import Tuple
from .nodes import Node

class NodeEvaluator:
    """Handles vectorized evaluation and stability filtering for AST nodes."""
    
    METABOLIC_THRESHOLD = 0.001 # epsilon

    @staticmethod
    def create_grid(res: int = 10, size: float = 10.0, offset: Tuple[float, float, float] = (0, 0, 0)) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Creates a 3D coordinate grid (X, Y, Z) centered at offset."""
        half = size / 2.0
        # Ensure the linspace is centered on the specific cell offset
        x = np.linspace(-half, half, res) + offset[0]
        y = np.linspace(-half, half, res) + offset[1]
        z = np.linspace(-half, half, res) + offset[2]
        return np.meshgrid(x, y, z, indexing='ij')

    @staticmethod
    def evaluate(node: Node, grid: Tuple[np.ndarray, np.ndarray, np.ndarray], t: float) -> np.ndarray:
        """Evaluates a node tree on the given grid and time with error suppression."""
        X, Y, Z = grid
        with np.errstate(all='ignore'):
            return node.evaluate(X, Y, Z, t)

    @classmethod
    def check_stability(cls, node: Node, grid: Tuple[np.ndarray, np.ndarray, np.ndarray], t_start: float = 0.0, t_end: float = 1.0) -> bool:
        """
        Stability Filter (3-tier):
        1. Finite Value: No NaN or Inf.
        2. Non-Zero: Sum of abs values > epsilon.
        3. Metabolic: Temporal variance > 0 (signal change over time).
        """
        # Snapshot 1
        res1 = cls.evaluate(node, grid, t_start)
        
        # 1. Finite Check
        if not np.all(np.isfinite(res1)):
            return False
            
        # 2. Non-Zero Check
        if np.sum(np.abs(res1)) <= cls.METABOLIC_THRESHOLD:
            return False
            
        # Snapshot 2 (for Metabolic Check)
        res2 = cls.evaluate(node, grid, t_end)
        
        # 1. Finite Check (Snapshot 2)
        if not np.all(np.isfinite(res2)):
            return False
            
        # 3. Metabolic Check (Variance over time)
        # Using standard deviation between two time steps as a proxy for metabolic activity
        diff = np.abs(res1 - res2)
        if np.max(diff) <= cls.METABOLIC_THRESHOLD:
            return False
            
        return True
