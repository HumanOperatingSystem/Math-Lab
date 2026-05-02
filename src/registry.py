from typing import List, Tuple, Dict, Any, Optional
import json
import hashlib
from datetime import datetime
from .persistence import PersistenceManager
from .nodes import Node
from .node_factory import NodeFactory

class ModuleRegistry:
    """Manages high-level module storage, retrieval, and combination tracking."""
    
    def __init__(self, persistence: Optional[PersistenceManager] = None):
        self.persistence = persistence or PersistenceManager()

    def register_module(self, node: Node, module_type: str, fitness: float, generation: int):
        """Saves a validated module to the database."""
        tree_json = json.dumps(node.to_dict())
        self.persistence.save_module(
            module_uuid=node.id,
            module_type=module_type.upper(),
            tree_json=tree_json,
            fitness=fitness,
            generation=generation
        )

    def get_champions(self, module_type: str, k: int = 9) -> List[Tuple[Node, float, int]]:
        """Retrieves the top-k modules of a given type."""
        rows = self.persistence.get_top_modules(module_type.upper(), k)
        champions = []
        for row in rows:
            node = NodeFactory.from_dict(json.loads(row['tree_json']))
            # Restore original UUID from DB
            node.id = row['uuid']
            champions.append((node, row['fitness_score'], row['id']))
        return champions

    def generate_combination_hash(self, s_id: int, h_id: int, b_id: int) -> str:
        """Generates a stable SHA-256 hash for a triad of modules."""
        # Sorted to ensure (S, H, B) vs (S, H, B) always yields same hash
        # Wait, the documents say "sorted [S_id, H_id, B_id]". 
        # But S, H, B are distinct roles, so [S, H, B] order matters for f(x,y,z,t)
        # However, to prevent redundant macro-fitness evaluation, 
        # we treat the specific combination as unique.
        ids = [str(s_id), str(h_id), str(b_id)]
        raw = ":".join(ids)
        return hashlib.sha256(raw.encode()).hexdigest()

    def log_evaluation(self, s_id: int, h_id: int, b_id: int, fitness: float, is_miracle: bool = False):
        """Logs a macro-evaluation to the combinations_log."""
        combo_hash = self.generate_combination_hash(s_id, h_id, b_id)
        self.persistence.log_combination(combo_hash, fitness, is_miracle)
        
        if is_miracle:
            # Metadata can store extra stats
            metadata = json.dumps({"fitness": fitness, "timestamp": str(datetime.now())})
            self.persistence.save_miracle(s_id, h_id, b_id, metadata)
