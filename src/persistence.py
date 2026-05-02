import sqlite3
import json
import os
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime

class PersistenceManager:
    """Handles low-level SQLite operations and schema management."""
    
    DB_PATH = "data/persistence.db"
    COMBINATIONS_LIMIT = 100000

    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path or self.DB_PATH
        if self.db_path != ":memory:":
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            self.conn = None
        else:
            self.conn = sqlite3.connect(":memory:", check_same_thread=False)
        self._init_db()

    def _get_connection(self):
        if self.db_path == ":memory:":
            return self.conn
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        """Initializes the database schema."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            
            # Create all tables cleanly
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS modules (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    uuid TEXT UNIQUE NOT NULL,
                    type TEXT NOT NULL,
                    tree_json TEXT NOT NULL,
                    fitness_score REAL DEFAULT 0.0,
                    generation INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS combinations_log (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    combination_hash TEXT UNIQUE NOT NULL,
                    macro_fitness REAL NOT NULL,
                    is_miracle BOOLEAN DEFAULT 0,
                    operator_configuration TEXT DEFAULT '(S*H)+B',
                    discovered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS miracles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    skeleton_id INTEGER NOT NULL,
                    heart_id INTEGER NOT NULL,
                    brain_id INTEGER NOT NULL,
                    lineage_type TEXT DEFAULT 'VOID',
                    parent_ids TEXT,
                    metadata TEXT,
                    archived_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (skeleton_id) REFERENCES modules(id),
                    FOREIGN KEY (heart_id) REFERENCES modules(id),
                    FOREIGN KEY (brain_id) REFERENCES modules(id)
                )
            ''')
            
            # The Champions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS champions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    s_tree TEXT NOT NULL,
                    h_tree TEXT NOT NULL,
                    b_tree TEXT NOT NULL,
                    name TEXT NOT NULL,
                    fitness REAL NOT NULL,
                    formula TEXT NOT NULL
                )
            ''')
            
            # Indexes for performance
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_modules_type ON modules(type)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_combinations_hash ON combinations_log(combination_hash)')
            
            conn.commit()

    def save_champion(self, s_json: str, h_json: str, b_json: str, name: str, fitness: float, formula: str):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO champions (s_tree, h_tree, b_tree, name, fitness, formula)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (s_json, h_json, b_json, name, fitness, formula))
            conn.commit()

    def get_all_champions(self) -> List[Dict[str, Any]]:
        with self._get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM champions ORDER BY fitness DESC')
            return [dict(row) for row in cursor.fetchall()]

    def delete_champion(self, champion_id: int):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM champions WHERE id = ?', (champion_id,))
            conn.commit()

    def save_to_db(self, organism: 'Organism'):
        print(f"[SAVE] Saving Champion '{organism.generate_name()}' with Fitness {organism.fitness:.2f} to DB.")
        self.save_champion(
            json.dumps(organism.S.to_dict()),
            json.dumps(organism.H.to_dict()),
            json.dumps(organism.B.to_dict()),
            organism.generate_name(),
            organism.fitness,
            organism.to_formula()
        )

    def load_from_db(self) -> List[Dict[str, Any]]:
        champions = self.get_all_champions()
        print(f"[LOAD] Found {len(champions)} champions in DB. Populating Grid 2.")
        return champions

    def save_module(self, module_uuid: str, module_type: str, tree_json: str, fitness: float, generation: int):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO modules (uuid, type, tree_json, fitness_score, generation)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(uuid) DO UPDATE SET
                    fitness_score = excluded.fitness_score,
                    generation = excluded.generation
            ''', (module_uuid, module_type, tree_json, fitness, generation))
            conn.commit()

    def get_top_modules(self, module_type: str, limit: int = 9) -> List[Dict[str, Any]]:
        with self._get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM modules 
                WHERE type = ? 
                ORDER BY fitness_score DESC 
                LIMIT ?
            ''', (module_type, limit))
            return [dict(row) for row in cursor.fetchall()]

    def log_combination(self, combo_hash: str, fitness: float, is_miracle: bool, operator_config: str = '(S*H)+B'):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            
            # FIFO enforcement for combinations_log
            cursor.execute('SELECT COUNT(*) FROM combinations_log')
            count = cursor.fetchone()[0]
            
            if count >= self.COMBINATIONS_LIMIT:
                cursor.execute('''
                    DELETE FROM combinations_log 
                    WHERE id IN (
                        SELECT id FROM combinations_log 
                        ORDER BY discovered_at ASC 
                        LIMIT ?
                    )
                ''', (count - self.COMBINATIONS_LIMIT + 1,))

            cursor.execute('''
                INSERT OR IGNORE INTO combinations_log (combination_hash, macro_fitness, is_miracle, operator_configuration)
                VALUES (?, ?, ?, ?)
            ''', (combo_hash, fitness, 1 if is_miracle else 0, operator_config))
            conn.commit()

    def save_miracle(self, s_id: int, h_id: int, b_id: int, lineage_type: str, parent_ids: List[int], metadata: str):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO miracles (skeleton_id, heart_id, brain_id, lineage_type, parent_ids, metadata)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (s_id, h_id, b_id, lineage_type, json.dumps(parent_ids), metadata))
            conn.commit()

    def get_top_void_champions(self, limit: int = 27) -> List[Dict[str, Any]]:
        with self._get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('''
                SELECT m.* 
                FROM miracles m
                WHERE m.lineage_type = 'VOID'
                ORDER BY m.id DESC 
                LIMIT ?
            ''', (limit,))
            return [dict(row) for row in cursor.fetchall()]

    def get_module_by_id_internal(self, module_uuid: str) -> Optional[Dict[str, Any]]:
        with self._get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM modules WHERE uuid = ?', (module_uuid,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_module_by_id(self, module_id: int) -> Optional[Dict[str, Any]]:
        with self._get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM modules WHERE id = ?', (module_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
