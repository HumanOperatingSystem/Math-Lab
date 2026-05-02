import random
import json
from typing import List, Dict
from .nodes import Node
from .organism import Organism
from .evolution import GrammarGuidedGenerator
from .evaluator import NodeEvaluator
from .persistence import PersistenceManager
import uuid

class VoidEngine:
    """Grid 1: Pure Discovery - Event-driven Crucible."""

    def __init__(self, persistence: PersistenceManager, population_size: int = 27):
        self.persistence = persistence
        self.population_size = population_size
        self.generator = GrammarGuidedGenerator(min_depth=5)
        self.evaluator = NodeEvaluator()
        
        self.slots: List[Optional[Organism]] = [None] * self.population_size
        self.current_frame = 0

    def run_tick(self):
        """Processes one evolution tick for Grid 1."""
        self.current_frame += 1
        
        for i in range(self.population_size):
            # Fill empty slots
            if self.slots[i] is None:
                self.slots[i] = self._generate_random_organism(self.current_frame)
                continue
            
            org = self.slots[i]
            age = self.current_frame - org.born_at
            
            # 1. Immortality / Promotion Check
            if age >= 5000:
                self._promote_to_db(org)
                self.slots[i] = None # Slot becomes available
                continue
                
            # 2. Fitness / Stability Check (minimum observation 200 frames)
            if age >= 200:
                grid = self.evaluator.create_grid(res=10)
                if not self.evaluator.check_stability(org.S, grid):
                    self.slots[i] = None # Natural death
                    continue
    
    def _generate_random_organism(self, born_at: int) -> Organism:
        s = self.generator.generate('SKELETON')
        h = self.generator.generate('HEART')
        b = self.generator.generate('BRAIN')
        
        s_id = str(uuid.uuid4())
        h_id = str(uuid.uuid4())
        b_id = str(uuid.uuid4())
        
        return Organism(s, h, b, s_id, h_id, b_id, lineage_type="VOID", parent_ids=[], operator_config="(S*H)+B", born_at=born_at)
    
    def _promote_to_db(self, org: Organism):
        # Save S, H, B modules
        for node, m_type, m_id in [(org.S, 'SKELETON', org.s_id), (org.H, 'HEART', org.h_id), (org.B, 'BRAIN', org.b_id)]:
            self.persistence.save_module(m_id, m_type, json.dumps(node.to_dict()), 1.0, 1)
        
        # Verify internal ID existence before miracle saving.
        s_row = self.persistence.get_module_by_id_internal(org.s_id)
        h_row = self.persistence.get_module_by_id_internal(org.h_id)
        b_row = self.persistence.get_module_by_id_internal(org.b_id)
        
        if s_row and h_row and b_row:
            self.persistence.save_miracle(
                s_row['id'],
                h_row['id'],
                b_row['id'],
                "VOID",
                [],
                "Immortal discovery from The Void"
            )


