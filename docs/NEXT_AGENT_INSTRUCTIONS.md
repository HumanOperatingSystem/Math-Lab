# INSTRUCTIONS FOR NEXT AGENT

**Objective:** Upgrade the "Math Life" engine to the **Open-Loop Evolutionary Pipeline**.

### 1. Context Bootstrapping
- Read `docs/CONTEXT.md` for a summary of the current codebase.
- Review `docs/Architecture/Evolution.md` for the new 3-grid open-loop specification.
- Internalize the new implementation plan in `docs/Roadmap.md`.

### 2. Immediate Task: Slice 1 of Evolved Roadmap
Begin by refactoring the core models and database schema:
- Update `src/organism.py` to include `lineage_type` (VOID, HYBRID, PERMUTATION) and `parent_ids`.
- Refactor the persistence layer in `src/persistence.py` to store these new fields.
- Modify `Organism.evaluate()` to allow dynamic operator configurations beyond the fixed `(S*H)+B`.

### 3. Key Constraints for Incoming Agent
- **Maintain Isosurface Rendering:** Do not break the `abs(f) < threshold` logic in `src/visualizer.py`.
- **Numerical Stability:** Keep using `np.errstate` to silence expected overflows in the random search.
- **Nucleus-First:** Ensure Slice 1 (Logic/Schema) is verified with a test script before touching the GUI.

### 4. Bootstrapping Prompt (Copy & Paste this to the new Agent):
> "I am handing off a project called 'Math Life'. It is a mathematical discovery engine. The core engine is built (AST, Visualizer, Persistence, basic Simulation), but we are now pivoting to an 'Open-Loop' architecture. Read `docs/CONTEXT.md` and `docs/Roadmap.md`. Your first goal is to execute **Slice 1: Core Ontology & Schema Upgrade** of the new roadmap. Start by analyzing the current `Organism` class and the SQLite schema, then propose the modifications to support Lineage tracking and dynamic operators."
