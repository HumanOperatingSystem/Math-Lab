import random
from typing import List, Optional, Union
from .nodes import Node, SourceNode, ModifierNode, OperatorNode

class GrammarGuidedGenerator:
    """Generates random AST nodes using a fully stochastic grammar."""
    
    MODIFIERS = ['sin', 'cos', 'exp', 'abs', 'sqrt', 'sqr']
    OPERATORS = ['add', 'sub', 'mul', 'div']
    SPATIAL = ['x', 'y', 'z']
    TEMPORAL = 't'
    
    def __init__(self, max_depth: int = 5):
        self.max_depth = max_depth

    def generate(self, module_type: str) -> Node:
        """Generates a fully diverse and random AST."""
        return self._random_tree(self.max_depth)

    def _random_tree(self, depth: int) -> Node:
        if depth <= 1:
            return SourceNode(random.choice(self.SPATIAL + [self.TEMPORAL] + [random.uniform(-1, 1)]))
        
        if random.random() < 0.4:
            op = random.choice(self.MODIFIERS)
            return ModifierNode(op, self._random_tree(depth - 1))
        else:
            op = random.choice(self.OPERATORS)
            return OperatorNode(op, self._random_tree(depth - 1), self._random_tree(depth - 1))

class MutationEngine:
    """Handles structural mutations."""
    def __init__(self, generator: GrammarGuidedGenerator):
        self.generator = generator

    def mutate(self, node: Node, module_type: str, mutation_rate: float = 0.2) -> Node:
        if random.random() < mutation_rate:
            return self.generator.generate(module_type)
        return node
