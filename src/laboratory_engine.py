from typing import List, Tuple
import random
import uuid
import json
from .organism import Organism

class LaboratoryEngine:
    """Grid 3: Genetic Synthesis & Breeding."""
    
    PERMUTATIONS = ["(S*H)+B", "(S+B)*H"]

    def __init__(self, gene_pool: List[Organism]):
        self.gene_pool = gene_pool

    def perform_crossover(self, parent1: Organism, parent2: Organism) -> Organism:
        """Performs true hybrid crossover by randomly choosing components."""
        s = random.choice([parent1.S, parent2.S])
        h = random.choice([parent1.H, parent2.H])
        b = random.choice([parent1.B, parent2.B])
        
        return Organism(
            s, h, b, 
            random.randint(0, 1000000), random.randint(0, 1000000), random.randint(0, 1000000),
            lineage_type="HYBRID",
            parent_ids=[parent1.s_id, parent2.s_id],
            operator_config=parent1.operator_config
        )

    def create_permutation(self, parent: Organism) -> Organism:
        """Creates a permutation variant from a single parent using the constrained set."""
        new_config = random.choice(self.PERMUTATIONS)
        return Organism(
            parent.S, parent.H, parent.B,
            str(uuid.uuid4()), str(uuid.uuid4()), str(uuid.uuid4()),
            lineage_type="PERMUTATION",
            parent_ids=[parent.s_id],
            operator_config=new_config
        )
