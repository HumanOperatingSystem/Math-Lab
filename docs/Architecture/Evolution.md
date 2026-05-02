Technical Design Document: 3-Grid Open-Loop Evolutionary Engine
1. Scope and Purpose
This document defines the architecture of an Open-Loop Pipeline for complete organism discovery. To preserve maximum exploration diversity, the system prohibits genetic feedback from the curated libraries into the random generation pool. The engine is divided into three distinct, non-overlapping 3x3x3 grids representing a linear progression from pure stochastic chaos to refined genetic engineering.
2. Core Philosophy: The Open-Loop Pipeline
Unlike standard genetic algorithms that reuse the population pool, this system enforces an unidirectional flow of information.
No Pollution of the Void: Grid 1 cannot accept genetic material from Grid 2 or Grid 3.
The Lineage Flow: The Void (Grid 1) 
→
→
 The Pantheon (Grid 2) 
→
→
 The Laboratory (Grid 3).
3. The 3-Grid Architecture
Grid 1: The Void (Pure Discovery)
Grid Size: 3x3x3 (27 slots).
Purpose: Pure, unadulterated search of the mathematical void.
Logic:
Every slot is a Complete Organism composed of randomized, grammar-valid trees for a Skeleton, a Heart, and a Brain.
New organisms are generated purely from stochastic operations based on predetermined heuristics, completely isolated from existing database champions.
Promotion: Organisms that satisfy the stability and metabolic thresholds for 
T
v
i
a
b
i
l
i
t
y
T 
viability
​
 
 (e.g., 200 frames) are serialized to the SQLite database and pushed to the Grid 2 queue.
Grid 2: The Pantheon (The Champion Archive)
Grid Size: 3x3x3 (27 slots).
Purpose: Curation and steady-state display of the original ancestors.
Logic:
This grid displays the top 27 highest-fitness organisms discovered directly from the Void.
These are the "Pure Lineage" organisms.
The Breeding Trigger: Grid 2 acts as the gene pool for the next layer. The system takes these 27 champions and performs Genetic Crossover and Parametric Mutations on them.
Grid 3: The Laboratory (Genetic Synthesis & Breeding)
Grid Size: 3x3x3 (27 slots).
Purpose: To evaluate the offspring, permutations, and refinements created by the Pantheon.
Logic:
This grid only receives data derived from Grid 2.
The SimulationEngine pulls two parent organisms from Grid 2, performs tree crossover on their Skeletons, Hearts, and Brains, applies subtle value mutations (constants tuning), and renders the offspring in Grid 3.
Permutation Testing: In addition to crossover, Grid 3 is where the engine tests the various operational permutations (e.g., 
S
×
H
+
B
S×H+B
 vs. 
S
+
H
×
B
S+H×B
) using the pristine modules of the Grid 2 champions.
4. Operational Logic & Data Flow
Step 1: The Continuous Search (Grid 1)
The engine maintains 27 active random formula trees. If an entity maintains bounded values and active metabolism, its AST is saved to the modules and miracles database tables.
Step 2: The Ranking (Grid 2)
The database continuously ranks the pure discoveries by their composite macro-fitness score. The top 27 are loaded into Grid 2's memory slots and mapped to the middle visual arena.
Step 3: The Combinatorial & Breeding Queue (Grid 3)
A background scheduler generates combinations and offspring from the Grid 2 pool.
Task 1 (Permutations): Takes a single champion's S, H, and B and cycles through order-of-operation permutations.
Task 2 (Crossover): Takes Champion 
A
A
 and Champion 
B
B
, swaps their AST branches, and generates a new hybrid organism.
These candidates are rendered in Grid 3. If a hybrid or permutation yields a higher fitness than its parents, it is flagged in the database as a "Master Miracle."
5. System Ontology Modifications
To support this open loop, the AST and Organism structures are updated as follows:
Organism Container: Now contains a lineage tag.
LINEAGE_VOID: Discovered purely by chance in Grid 1.
LINEAGE_HYBRID: Created in the Lab (Grid 3) via crossover.
LINEAGE_PERMUTATION: Created in the Lab (Grid 3) via operation shuffling.
Evaluation Operator: The interaction function 
f
(
x
,
y
,
z
,
t
)
f(x,y,z,t)
 must now be stored as a property of the organism, allowing Grid 3 to test different operator arrangements beyond the standard 
(
S
×
H
)
+
B
(S×H)+B
.
6. Persistence Schema Updates
miracles Table: Added lineage_type (TEXT) and parent_ids (TEXT, comma-separated UUIDs) to track the family tree from Grid 1 to Grid 3.
combinations_log Table: Expanded to track not just combined modules, but specific operations applied between them.