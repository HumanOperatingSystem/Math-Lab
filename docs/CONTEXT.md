# Math Life: Project Handoff Context

## 1. Project Overview
**Math Life** is a Discovery Engine for evolved mathematical "organisms." It uses a 3-grid evolutionary pipeline to move from stochastic chaos to engineered miracles.

## 2. Technical Stack
- **Engine:** Python 3.10+
- **Math:** NumPy (Vectorized evaluation)
- **Visuals:** PyQt6 + PyQtGraph (Hardware-accelerated OpenGL 3D point clouds)
- **AI:** PyTorch (Meta-NN for synergy prediction)
- **Persistence:** SQLite3 (Relational storage for modules and miracles)

## 3. Current Implementation Status (v1.0 Core)
The initial "Nucleus" prototype is functional. The following Slices are implemented:
- **AST Engine (`src/nodes.py`, `src/evaluator.py`):** Recursive mathematical trees with high-speed NumPy evaluation and 3-tier stability filters.
- **Persistence (`src/persistence.py`, `src/registry.py`):** SQLite schema with `modules`, `combinations_log`, and `miracles`. Supports FIFO purging at 100k entries.
- **Simulation (`src/simulation.py`, `src/evolution.py`):** Grammar-guided random generation and structural mutation.
- **Integration (`src/integration.py`, `src/macro_fitness.py`):** Combinatorial synthesis of $S \times H + B$ organisms with macro-synergy scoring.
- **Visualizer (`src/main_window.py`, `src/grid_manager.py`):** 3D dashboard with isosurface rendering and spatial partitioning.
- **Intelligence (`src/intelligence.py`):** PyTorch Meta-NN for predicting organism synergy and parametric constant optimization.

## 4. Key Architectural Decisions
- **Isosurface Rendering:** Uses an `abs(f) < threshold` filter to render the "skin" of formulas rather than solid volumes.
- **Numerical Silencing:** Extensive use of `np.errstate(all='ignore')` to handle overflows/NaNs common in random math discovery.
- **Grid Layout:** Three distinct 3x3x3 wireframe zones (Chaos, Library, Miracle) with 10-unit cell spacing.

## 5. The Pivot: Open-Loop Evolution
The project has recently shifted to an **Open-Loop Pipeline** (defined in `docs/Architecture/Evolution.md`). 
- **Goal:** Prevent genetic feedback from polluting the pure discovery pool.
- **New Roadmap:** Documented in `docs/Roadmap.md`. Implementation of this new roadmap has **NOT** yet begun.

## 6. Project Structure
- `src/`: Core logic modules.
- `docs/Architecture/`: Detailed specs for math, fitness, and evolution.
- `tests/`: Verification scripts for each slice.
- `main.py`: Entry point for the GUI.
- `data/persistence.db`: Local discovery database.
