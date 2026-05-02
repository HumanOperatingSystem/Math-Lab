import itertools
import numpy as np
from typing import List, Tuple, Optional
from .organism import Organism
from .registry import ModuleRegistry
from .macro_fitness import MacroFitnessEvaluator
from .evaluator import NodeEvaluator
from .intelligence import IntelligenceManager

class IntegrationManager:
    """Orchestrates the synthesis of organisms from modules."""
    
    MIRACLE_THRESHOLD = 0.85
    LIFE_SURVIVAL_GOAL = 500

    def __init__(self, registry: ModuleRegistry, evaluator: NodeEvaluator):
        self.registry = registry
        self.evaluator = evaluator
        self.intelligence = IntelligenceManager()
        self.active_organism: Optional[Organism] = None
        self.combination_queue: List[Tuple[int, int, int]] = []

    def refresh_combinations(self):
        """Loads top-9 champions of each type and queues all permutations."""
        skeletons = self.registry.get_champions("SKELETON", k=9)
        hearts = self.registry.get_champions("HEART", k=9)
        brains = self.registry.get_champions("BRAIN", k=9)
        
        # Get DB IDs and Nodes
        # We need nodes to predict synergy
        s_data = [(row[2], row[0]) for row in skeletons]
        h_data = [(row[2], row[0]) for row in hearts]
        b_data = [(row[2], row[0]) for row in brains]
        
        # Cartesian product
        all_combos = list(itertools.product(s_data, h_data, b_data))
        
        # Score each combo using the Meta-NN
        scored_combos = []
        for s, h, b in all_combos:
            prediction = self.intelligence.predict_synergy(s[1], h[1], b[1])
            scored_combos.append(((s[0], h[0], b[0]), prediction))
            
        # Sort by predicted synergy
        scored_combos.sort(key=lambda x: x[1], reverse=True)
        self.combination_queue = [c[0] for c in scored_combos]
        
        if len(self.combination_queue) > 0:
            print(f"IntegrationManager: Queued {len(self.combination_queue)} permutations (Neuraly Ranked).")

    def get_next_organism(self) -> Optional[Organism]:
        """Synthesizes the next organism in the queue."""
        if not self.combination_queue:
            self.refresh_combinations()
            if not self.combination_queue: return None
            
        s_id, h_id, b_id = self.combination_queue.pop(0)
        
        # Retrieve nodes from registry (need a way to get node by ID)
        # Extending PersistenceManager/Registry slightly
        s_data = self.registry.persistence.get_module_by_id(s_id)
        h_data = self.registry.persistence.get_module_by_id(h_id)
        b_data = self.registry.persistence.get_module_by_id(b_id)
        
        from .node_factory import NodeFactory
        import json
        
        skeleton = NodeFactory.from_dict(json.loads(s_data['tree_json']))
        heart = NodeFactory.from_dict(json.loads(h_data['tree_json']))
        brain = NodeFactory.from_dict(json.loads(b_data['tree_json']))
        
        return Organism(skeleton, heart, brain, s_id, h_id, b_id)

    def process_tick(self, organism: Organism, grid: tuple, t: float):
        """Updates organism fitness and checks for Miracle status."""
        # 1. Evaluate Stability
        # Using a simplified check for the combined organism
        res = organism.evaluate(*grid, t)
        if not np.all(np.isfinite(res)):
            organism.is_active = False
            return

        # 2. Calculate Macro Fitness
        score = MacroFitnessEvaluator.calculate_macro_fitness(organism, grid, self.evaluator, t)
        organism.fitness = score
        organism.survival_ticks += 1
        
        # 3. Miracle Promotion
        if organism.fitness > self.MIRACLE_THRESHOLD and organism.survival_ticks >= self.LIFE_SURVIVAL_GOAL:
            print(f"!!! MIRACLE DISCOVERED !!! Combo({organism.s_id}, {organism.h_id}, {organism.b_id})")
            self.registry.log_evaluation(
                organism.s_id, organism.h_id, organism.b_id, 
                organism.fitness, is_miracle=True
            )
            organism.is_active = False # Archive and move on
        elif organism.survival_ticks >= self.LIFE_SURVIVAL_GOAL:
            # Reached goal but not a miracle
            self.registry.log_evaluation(
                organism.s_id, organism.h_id, organism.b_id, 
                organism.fitness, is_miracle=False
            )
            organism.is_active = False
