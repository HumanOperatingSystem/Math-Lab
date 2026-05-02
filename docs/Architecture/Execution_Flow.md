Technical Design Document: Execution Logic Flow
1. Scope and Purpose
This document defines the lifecycle, event loop, and operational state-machine of the main.py application. It ensures the simulation heartbeat remains stable and predictable across generations.
2. Global Event Loop (The Heartbeat)
The application follows a linear, non-blocking execution cycle managed by the QApplication event loop.
Initialization Phase:
Load SQLite database.
Initialize GridManager (Allocate spatial offsets for the three 3x3x3 grids).
Initialize Registry (Load existing champions from DB).
Spawn initial population (Fill Chaos Grid with random trees).


The Tick Cycle (30ms Interval):
Evaluation Phase: SimulationEngine iterates through all active modules in all grids.
Calculate 
f(x,y,z,t)
f(x,y,z,t)
 for every active entity.
Validate results against Finite Value, Non-Zero, and Metabolic thresholds.


Selection & Promotion Phase:
If Fitness > threshold: Trigger Registry.add_component().
If Fitness < threshold: Purge entity and spawn a mutated child (Mutation of Tree nodes).


Assembly Phase (Integration):
If new components exist in Registry: Execute CombinationQueue (Process 1 permutation per tick).
Inject synthesized Miracles into Grid 3.


Rendering Phase:
GridManager aggregates all point clouds.
IVisualizerAdapter updates the GLScatterPlotItem buffer.
QApplication redraws the scene.




3. State-Machine Transitions
Idle: System awaiting component generation.
Active: Continuous evaluation and mutation loop.
Synthesis: Background processing of component permutations.
Emergency Purge: Triggered upon ComputationOverflowException; immediate cleanup of invalid formula trees.
4. Concurrency Model
Main Thread: Dedicated exclusively to the GUI Event Loop and Visualization Updates.
Worker Thread (Simulation Manager): Handles the CPU-intensive evaluation of trees and fitness calculations.
Synchronization: State snapshots are passed from the Worker to the Main thread via thread-safe queues at the end of each evaluation cycle.
5. Lifecycle Hooks
on_start(): Restore session from database.
on_update(): Execute Tick Cycle.
on_save(): Serialize champion modules and database log.
on_exit(): Cleanup visual buffer and database connections.




