To build this without breaking it, you must use a "Vertical Slice" strategy. You aren't building three cubes; you are building one "Simulation Core" and iterating on it until it can support three grids.
Here is the logical sequence of implementation. Do not deviate from this order.
Phase 1: The "Nucleus" (The Single-Grid Visualizer)
Goal: Get the math and the window working.
Implement the Node tree structure (The Grammar).
Implement the GridManager for a single 3x3x3 grid.
Implement the update() loop using pyqtgraph.
Verification: You should see 27 slots on the screen, all animating with simple sine/cosine logic.
Why: If this doesn't run, the rest of the project is impossible.
Phase 2: The "Biological" Core (Evolution & Fitness)
Goal: Prove that your math can "die" or "succeed."
Implement the FitnessEvaluator. Create the "Survival Filter" (Finite, Non-Zero, Metabolic).
Add a "Kill/Replace" function in the update() loop. When an organism's fitness drops to zero, the system should delete that tree and generate a new one.
Verification: You should see "flickering" in your grid—slots where the math "dies" and is instantly replaced by a new, random formula.
Phase 3: The "Library & Ledger" (Persistence)
Goal: Stop losing your work.
Implement the SQLite database and the Registry.
Add a Save button (or an auto-save logic) that pushes a tree to the modules table if it stays "alive" for 500 frames.
Verification: Close the app, re-open it, and verify that the "Champions" are loaded back into the grid from the database.
Phase 4: The "3-Grid" Expansion (The Architecture)
Goal: Scale the visuals.
Update GridManager to partition the screen into three zones (Chaos, Library, Miracles).
Map the 27 formulas to the "Chaos" zone.
Implement the CombinationQueue that pulls components from the Registry and injects them into the "Miracle" zone.
Verification: You see the Chaos grid churning, the Library populating with saved modules, and the Miracle grid slowly filling up with integrated organisms.
Phase 5: The "Meta-Brain" (Neural Integration)
Goal: Optimization.
Integrate PyTorch.
Connect the Combinations_Log database to the Meta-NN.
Let the NN start "predicting" which combinations will be miracles.
Your Immediate Action Plan (The "Nucleus" Script)
Start your new chat with the agent and give it this specific prompt for Phase 1:
"We are starting the implementation of Phase 1: The Nucleus. Our goal is to create a single-file Python prototype that displays a 3x3x3 grid (27 slots) and renders formulas using the Node AST structure.
Requirements:
Node Class: Must handle basic atoms (sin, add, mul, x, y, z, t).
GridManager: Must contain a list of 27 Node trees and their respective (x, y, z) spatial offsets.
Rendering Loop: Must use pyqtgraph to render all 27 trees in one GLScatterPlotItem.
Lifecycle: Include the proper QApplication event loop so the window stays open.
Keep it to a single file. Do not create external modules yet. Do not implement the database yet. I just want to see 27 moving formulas on the screen."