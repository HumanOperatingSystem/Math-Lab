Technical Design Document: Persistence Schema
1. Scope and Purpose
This document defines the relational database architecture required to ensure state persistence, evolutionary history, and the avoidance of redundant computation. It provides the "Memory" for the discovery engine.
2. Database Engine
Engine: SQLite (Serverless, file-based, thread-safe).
Location: /data/persistence.db
3. Schema Definitions
3.1 Table: modules
Stores the validated "Molecules" (Skeletons, Hearts, Brains).
id: INTEGER PRIMARY KEY AUTOINCREMENT
uuid: TEXT UNIQUE (System-wide unique ID)
type: TEXT (Constraint: 'SKELETON', 'HEART', 'BRAIN')
tree_json: TEXT (Serialized AST structure)
fitness_score: REAL
generation: INTEGER
created_at: TIMESTAMP
3.2 Table: combinations_log
Tracks permutations already evaluated to prevent redundant computation in the Miracle Archive.
id: INTEGER PRIMARY KEY
combination_hash: TEXT UNIQUE (SHA-256 hash of sorted [S_id, H_id, B_id])
macro_fitness: REAL
is_miracle: BOOLEAN
discovered_at: TIMESTAMP
3.3 Table: miracles
Stores the "Champions"—fully integrated organisms that pass the high-level life test.
id: INTEGER PRIMARY KEY
skeleton_id: INTEGER (Foreign Key referencing modules.id)
heart_id: INTEGER (Foreign Key referencing modules.id)
brain_id: INTEGER (Foreign Key referencing modules.id)
metadata: TEXT (JSON containing visual snapshot data/stats)
archived_at: TIMESTAMP
4. Data Access Protocols (DAO)
Transaction Integrity: All INSERT operations into miracles and combinations_log must be wrapped in atomic transactions to prevent database corruption during the high-speed evaluation loop.
Indexing:
Index on modules.type for rapid registry population.
Index on combinations_log.combination_hash for constant-time lookup (
O(1)
O(1)
) to prevent re-computation.


Query Constraints: Queries fetching components for synthesis must be limited to the TOP 9 per type, ordered by fitness_score DESC.
5. Persistence Strategy
Auto-Save: The SimulationManager shall trigger a commit to the database whenever a component's fitness improves by 
Δ>0.05
Δ>0.05
 or when a new Miracle is synthesized.
Recovery: Upon on_start(), the system must query the modules table to reconstruct the Registry state before the Chaos Grid initiates its first generation.

Status: This schema is the definitive storage contract. All future persistence logic must map directly to these three tables. No hidden files or ad-hoc binary blobs are permitted.




