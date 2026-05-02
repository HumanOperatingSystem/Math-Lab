from typing import Dict, Any
from .nodes import Node, SourceNode, ModifierNode, OperatorNode

class NodeFactory:
    """Factory for creating Node instances from dictionaries."""
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> Node:
        node_type = data.get("type")
        if node_type == "SourceNode":
            return SourceNode.from_dict(data)
        elif node_type == "ModifierNode":
            return ModifierNode.from_dict(data)
        elif node_type == "OperatorNode":
            return OperatorNode.from_dict(data)
        else:
            raise ValueError(f"Unknown node type in factory: {node_type}")
