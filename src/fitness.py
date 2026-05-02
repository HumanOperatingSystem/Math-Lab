import numpy as np
from .nodes import Node
from .evaluator import NodeEvaluator

class FitnessEvaluator:
    """Implements specialized metrics for S, H, and B modules."""

    @staticmethod
    def calculate_entropy(data: np.ndarray) -> float:
        """Calculates Shannon entropy using numpy."""
        # Flatten and normalize to sum to 1 (probability distribution)
        flat = data.flatten()
        flat = flat - np.min(flat)
        total = np.sum(flat)
        if total == 0: return 0.0
        p = flat / total
        # Shannon entropy: -sum(p * log(p))
        return -np.sum(p * np.log(p + 1e-9))

    @staticmethod
    def evaluate_skeleton(data: np.ndarray) -> float:
        """Fs: Structural Sparsity & Symmetry."""
        # Sparsity: Inverse of entropy (lower entropy = more structure)
        S = FitnessEvaluator.calculate_entropy(data)
        sparsity = 1.0 / (1.0 + S)
        
        # Symmetry: Compare with flipped versions
        flipped_x = np.flip(data, axis=0)
        sym_x = 1.0 - (np.mean(np.abs(data - flipped_x)) / (np.max(data) - np.min(data) + 1e-9))
        
        return float(sparsity * sym_x)

    @staticmethod
    def evaluate_heart(node: Node, grid: tuple, evaluator: NodeEvaluator) -> float:
        """Fh: Periodicity & Limit Cycles (Autocorrelation)."""
        # Sample across 10 time steps
        samples = []
        for t in np.linspace(0, 10, 10):
            samples.append(evaluator.evaluate(node, grid, t).mean())
        
        samples = np.array(samples)
        if np.std(samples) < 1e-9: return 0.0
        
        # Basic autocorrelation at lag 1
        corr = np.corrcoef(samples[:-1], samples[1:])[0, 1]
        return float(max(0, corr))

    @staticmethod
    def evaluate_brain(node: Node, grid: tuple, evaluator: NodeEvaluator) -> float:
        """Fb: Trajectory Variance (Gradient stability)."""
        res1 = evaluator.evaluate(node, grid, 0.0)
        res2 = evaluator.evaluate(node, grid, 0.1)
        
        # Mean squared difference between adjacent time steps
        diff = np.mean((res1 - res2)**2)
        # Reward non-zero but bounded movement
        return float(min(1.0, diff * 10))

    @classmethod
    def score_module(cls, node: Node, module_type: str, grid: tuple, evaluator: NodeEvaluator) -> float:
        """Route to specific fitness function with error suppression."""
        with np.errstate(all='ignore'):
            module_type = module_type.upper()
            if module_type == 'SKELETON':
                data = evaluator.evaluate(node, grid, 0.0)
                return cls.evaluate_skeleton(data)
            elif module_type == 'HEART':
                return cls.evaluate_heart(node, grid, evaluator)
            elif module_type == 'BRAIN':
                return cls.evaluate_brain(node, grid, evaluator)
            return 0.0
