import numpy as np
import random
import hashlib
import json
from typing import Dict, Any, Optional, List, Callable, Tuple
from .nodes import Node

class Organism:
    """The macro-entity composed of Skeleton, Heart, and Brain modules."""

    # ... __init__ ...

    def get_dna_hash(self) -> str:
        """Generates a unique SHA-256 fingerprint for this organism's AST trees."""
        dna_str = f"{json.dumps(self.S.to_dict())}|{json.dumps(self.H.to_dict())}|{json.dumps(self.B.to_dict())}"
        return hashlib.sha256(dna_str.encode()).hexdigest()

    def __init__(
        self, 
        skeleton: Node, 
        heart: Node, 
        brain: Node, 
        s_id: int, 
        h_id: int, 
        b_id: int,
        lineage_type: str = "VOID",
        parent_ids: List[int] = None,
        operator_config: str = "(S*H)+B",
        born_at: int = 0
    ):
        self.S = skeleton
        self.H = heart
        self.B = brain
        
        self.s_id = s_id
        self.h_id = h_id
        self.b_id = b_id
        
        self.lineage_type = lineage_type
        self.parent_ids = parent_ids or []
        self.operator_config = operator_config
        self.born_at = born_at
        
        # Configure dynamic operator
        self.operator_func = self._get_operator_func(operator_config)
        
        self.fitness = 0.0
        self.survival_ticks = 0
        self.is_active = True
        self.age = 0

    def evaluate(self, X: np.ndarray, Y: np.ndarray, Z: np.ndarray, t: float) -> np.ndarray:
        """Unified phenotypic expression using AST trees."""
        try:
            s_val = self.S.evaluate(X, Y, Z, t)
            h_val = self.H.evaluate(X, Y, Z, t)
            b_val = self.B.evaluate(X, Y, Z, t)
            return (s_val * h_val) + b_val
        except Exception as e:
            return np.full_like(X, 1000.0) # Outside threshold

    def generate_name(self) -> str:
        """Generates a deterministic 3-word name based on the organism's UUID."""
        random.seed(self.s_id)
        adj = ["Pulsing", "Shifting", "Glowing", "Deep", "Fractal", "Radiant", "Void", "Spectral"]
        noun = ["Orb", "Weaver", "Shaper", "Entity", "Core", "Nexus", "Pulse", "Fold"]
        verb = ["Engine", "Watcher", "Dancer", "Singer", "Builder", "Shifter", "Dreamer", "Spiral"]
        return f"{random.choice(adj)} {random.choice(noun)} {random.choice(verb)}"

    def get_points(self, t: float, offset_x: float, offset_y: float, offset_z: float) -> Tuple[np.ndarray, np.ndarray]:
        # 1. Local coordinate grid
        coords = np.linspace(-5.0, 5.0, 25)
        X, Y, Z = np.meshgrid(coords, coords, coords)

        # 2. Evaluate
        try:
            raw_math = self.S.evaluate(X, Y, Z, t) + self.H.evaluate(X, Y, Z, t) + self.B.evaluate(X, Y, Z, t)
        except Exception:
            return np.empty((0, 3)), np.empty((0, 4))

        # 3. THE BOUNDARY PENALTY
        boundary_penalty = (X**2 + Y**2 + Z**2) / 10.0
        V = raw_math + boundary_penalty

        # 4. Adaptive Isosurface Filter
        # Start with 1.5, expand to 5.0 if the structure is too sparse
        threshold = 1.5
        mask = np.abs(V) < threshold

        pts_x, pts_y, pts_z = X[mask], Y[mask], Z[mask]

        # Adaptive fall-back: if structure is too sparse, expand threshold
        if len(pts_x) < 50:
            threshold = 5.0
            mask = np.abs(V) < threshold
            pts_x, pts_y, pts_z = X[mask], Y[mask], Z[mask]

        # Update fitness if shape has volume
        if len(pts_x) > 0:
            spatial_complexity = (np.std(pts_x) + np.std(pts_y) + np.std(pts_z)) * 50.0
            self.fitness = max(getattr(self, 'fitness', 0.0), spatial_complexity)

        # 5. Offset
        pts = np.column_stack((pts_x + offset_x, pts_y + offset_y, pts_z + offset_z))

        # 6. Bioluminescence
        dist = np.sqrt((pts_x)**2 + (pts_y)**2 + (pts_z)**2)
        colors = np.zeros((len(dist), 4))
        colors[:, 0] = np.clip(1.0 - (dist / 10.0), 0, 1)
        colors[:, 1] = np.clip(1.0 - (dist / 10.0), 0, 1)
        colors[:, 2] = np.clip(dist / 10.0, 0, 1)
        colors[:, 3] = 0.8

        return pts, colors


    def _get_operator_func(self, config: str) -> Callable:
        if config == "(S*H)+B":
            return lambda s, h, b: (s * h) + b
        elif config == "(S+H)*B":
            return lambda s, h, b: (s + h) * b
        else:
            raise ValueError(f"Unknown operator config: {config}")

    def to_formula(self) -> str:
        """Serializes the AST into a human-readable formula string."""
        def _node_to_str(node: Node) -> str:
            from .nodes import ModifierNode, OperatorNode, SourceNode
            if isinstance(node, SourceNode):
                return str(node.value)
            elif isinstance(node, ModifierNode):
                return f"{node.op}({_node_to_str(node.child)})"
            elif isinstance(node, OperatorNode):
                return f"({_node_to_str(node.left)} {node.op} {_node_to_str(node.right)})"
            return "?"
        return f"({_node_to_str(self.S)} * {_node_to_str(self.H)}) + {_node_to_str(self.B)}"
