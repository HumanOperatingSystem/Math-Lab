import numpy as np
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any, Union
import uuid
import json

class Node(ABC):
    """Base class for all AST nodes."""
    def __init__(self):
        self.id = str(uuid.uuid4())

    @abstractmethod
    def evaluate(self, x: np.ndarray, y: np.ndarray, z: np.ndarray, t: float) -> np.ndarray:
        """Evaluates the node given spatial coordinates and time."""
        pass

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Serializes the node to a dictionary."""
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Node':
        """Deserializes a node from a dictionary."""
        pass

class SourceNode(Node):
    """Leaf nodes representing variables or constants."""
    def __init__(self, value: Union[str, float]):
        super().__init__()
        self.value = value # 'x', 'y', 'z', 't' or a float constant

    def evaluate(self, x: np.ndarray, y: np.ndarray, z: np.ndarray, t: float) -> np.ndarray:
        if self.value == 'x': return x
        if self.value == 'y': return y
        if self.value == 'z': return z
        if self.value == 't': return np.full_like(x, t)
        if isinstance(self.value, (int, float)):
            return np.full_like(x, self.value)
        raise ValueError(f"Unknown SourceNode value: {self.value}")

    def to_dict(self) -> Dict[str, Any]:
        return {"type": "SourceNode", "value": self.value}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'SourceNode':
        return cls(data['value'])

class ModifierNode(Node):
    """Unary operators for mathematical transforms."""
    OPERATORS = {
        'sin': np.sin,
        'cos': np.cos,
        'exp': np.exp,
        'log': lambda val: np.log(np.abs(val) + 1e-9),
        'abs': np.abs,
        'sqrt': lambda val: np.sqrt(np.abs(val)),
        'sqr': np.square
    }

    def __init__(self, op: str, child: Node):
        super().__init__()
        if op not in self.OPERATORS:
            raise ValueError(f"Unknown Modifier operator: {op}")
        self.op = op
        self.child = child

    def evaluate(self, x: np.ndarray, y: np.ndarray, z: np.ndarray, t: float) -> np.ndarray:
        child_val = self.child.evaluate(x, y, z, t)
        with np.errstate(all='ignore'):
            # Clip for numerical stability
            val = np.clip(child_val, -20, 20) if self.op == 'exp' else np.clip(child_val, -1e6, 1e6)
            return self.OPERATORS[self.op](val)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": "ModifierNode",
            "op": self.op,
            "child": self.child.to_dict()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'ModifierNode':
        from .node_factory import NodeFactory
        return cls(data['op'], NodeFactory.from_dict(data['child']))

class OperatorNode(Node):
    """Binary operators for arithmetic aggregation."""
    OPERATORS = {
        'add': np.add,
        'sub': np.subtract,
        'mul': np.multiply,
        'div': lambda a, b: np.divide(a, b, out=np.zeros_like(a), where=b!=0)
    }

    def __init__(self, op: str, left: Node, right: Node):
        super().__init__()
        if op not in self.OPERATORS:
            raise ValueError(f"Unknown Operator: {op}")
        self.op = op
        self.left = left
        self.right = right

    def evaluate(self, x: np.ndarray, y: np.ndarray, z: np.ndarray, t: float) -> np.ndarray:
        l_val = self.left.evaluate(x, y, z, t)
        r_val = self.right.evaluate(x, y, z, t)
        # Clamp inputs to OperatorNode as well to prevent exponential growth in trees
        l_val = np.clip(l_val, -1e6, 1e6)
        r_val = np.clip(r_val, -1e6, 1e6)
        with np.errstate(all='ignore'):
            return self.OPERATORS[self.op](l_val, r_val)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": "OperatorNode",
            "op": self.op,
            "left": self.left.to_dict(),
            "right": self.right.to_dict()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'OperatorNode':
        from .node_factory import NodeFactory
        return cls(
            data['op'], 
            NodeFactory.from_dict(data['left']), 
            NodeFactory.from_dict(data['right'])
        )
