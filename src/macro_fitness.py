import numpy as np
from .fitness import FitnessEvaluator

class MacroFitnessEvaluator:
    """Calculates synergy scores for integrated organisms."""
    
    W1, W2, W3 = 0.4, 0.4, 0.2 # Weights for Entropy, Variance, Jitter

    @staticmethod
    def calculate_macro_fitness(organism, grid, evaluator, t_current: float) -> float:
        """
        Fitness_macro = w1(Fentropy) + w2(Fvariance) - w3(Fjitter)
        """
        with np.errstate(all='ignore'):
            # Snapshot at t and t+dt
            dt = 0.1
            res_t = organism.evaluate(*grid, t_current)
            res_tdt = organism.evaluate(*grid, t_current + dt)
            
            # 1. Fentropy (Complexity)
            f_entropy = FitnessEvaluator.calculate_entropy(res_t)
            
            # 2. Fvariance (Metabolism)
            # Using variance across the spatial field at a single point in time
            f_variance = np.std(res_t) / (np.max(res_t) - np.min(res_t) + 1e-9)
            
            # 3. Fjitter (Structural Integrity)
            # Temporal derivative of the boundary (simplified as max change)
            f_jitter = np.max(np.abs(res_t - res_tdt))
            
            # Normalized scores (clamped)
            s1 = min(1.0, f_entropy / 10.0)
            s2 = min(1.0, f_variance)
            s3 = min(1.0, f_jitter)
            
            macro_score = (MacroFitnessEvaluator.W1 * s1) + (MacroFitnessEvaluator.W2 * s2) - (MacroFitnessEvaluator.W3 * s3)
            return float(max(0.0, macro_score))

    @classmethod
    def set_weights(cls, w1, w2, w3):
        cls.W1, cls.W2, cls.W3 = w1, w2, w3
