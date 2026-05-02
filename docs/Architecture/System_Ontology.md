Technical Design Document: System Ontology
1. Scope and Purpose
This document defines the core hierarchical data structures and semantic rules governing the "Math Life" Discovery Engine. It establishes the mathematical and logical definitions for all entities within the system.
2. Primitive Elements (Atoms)
The system operates on an Abstract Syntax Tree (AST) composed of three categories of nodes:
Source Nodes (Leafs):
Variables: x, y, z (spatial domain), t (temporal domain).
Constants: c (numerical scalar values).


Modifier Nodes (Unary Operators):
Mathematical transforms: sin, cos, exp, log, abs, sqrt, sqr.


Operator Nodes (Binary Operators):
Arithmetic aggregators: add (+), sub (-), mul (*), div (/).


3. Module Hierarchy (Molecules)
Modules are the functional sub-structures of an organism. Each module is a valid, tree-based mathematical expression serving a specific role:
Skeleton (S): Defines the spatial manifold.
Constraint: Must contain at least one Source node mapped to spatial variables (x, y, z).


Heart (H): Defines the temporal rhythm.
Constraint: Must contain at least one Source node mapped to temporal variable (t).


Brain (B): Defines the dynamic trajectory.
Constraint: Must contain a mixed set of spatial and temporal variables to define movement vectors.


4. Organism Definition (The Macro-Entity)
An Organism is the composition of the three functional modules.
Data Structure: A container object comprising three root Node pointers: self.S, self.H, self.B.
Evaluation Logic: The phenotypic expression is defined by the interaction function:
f(x,y,z,t)=(S×H)+B
f(x,y,z,t)=(S×H)+B


State: Each organism instance maintains:
UUID: Unique Identifier.
Genome: The three tree-based definitions.
Fitness: A scalar value representing the survival metric.
Status: Boolean flag (Active, Archived, or Expired).


5. Syntactic Grammar Rules
To ensure all entities remain stable and computable, every tree node must satisfy these recursive rules:
Closure: Every operator node must have children that satisfy the type requirements of that operator.
Boundedness: The tree must not contain recursive structures that lead to infinite growth.
Type Safety: Source nodes act as identity, Modifier nodes act as mapping, Operator nodes act as reduction.
6. Stability Criteria (The "Life" Metric)
All modules and organisms are subject to evaluation against three binary filters:
Finite Value Check: 
f(x,y,z,t)≠NaN∧≠±∞
f(x,y,z,t)
=NaN∧
=±∞
.
Non-Zero Check: 
∑∣f(x,y,z,t)∣>ϵ
∑∣f(x,y,z,t)∣>ϵ
 (where 
ϵ
ϵ
 is the minimal signal threshold).
Metabolic Check: 
σ(f(t1),f(t2))>0
σ(f(t
1
​
),f(t
2
​
))>0
 (Temporal Variance across different time states must be non-zero).


