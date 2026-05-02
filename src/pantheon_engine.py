from typing import List, Dict, Any
from .persistence import PersistenceManager
from .organism import Organism
from .node_factory import NodeFactory
import json

class PantheonEngine:
    """Grid 2: The Champion Archive - Curated Gene Pool."""

    def __init__(self, persistence: PersistenceManager):
        self.persistence = persistence
        self.champions: List[Organism] = []

    def refresh_archive(self):
        """Pulls the top 27 VOID organisms from the DB."""
        champion_rows = self.persistence.get_top_void_champions(limit=27)
        self.champions = []
        for row in champion_rows:
            self.champions.append(self._reconstruct_organism(row))

    def _reconstruct_organism(self, miracle_row: Dict[str, Any]) -> Organism:
        s_module = self.persistence.get_module_by_id(miracle_row['skeleton_id'])
        h_module = self.persistence.get_module_by_id(miracle_row['heart_id'])
        b_module = self.persistence.get_module_by_id(miracle_row['brain_id'])
        
        s_node = NodeFactory.from_dict(json.loads(s_module['tree_json']))
        h_node = NodeFactory.from_dict(json.loads(h_module['tree_json']))
        b_node = NodeFactory.from_dict(json.loads(b_module['tree_json']))
        
        return Organism(
            s_node, h_node, b_node,
            s_module['uuid'], h_module['uuid'], b_module['uuid'],
            lineage_type=miracle_row['lineage_type'],
            parent_ids=json.loads(miracle_row['parent_ids']) if miracle_row['parent_ids'] else []
        )

    def get_gene_pool(self) -> List[Organism]:
        """Provides the curated pool for breeding."""
        return self.champions
