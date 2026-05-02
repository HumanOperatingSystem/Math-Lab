Technical Design Document: Technology Stack
1. Scope and Purpose
This document defines the software environment, libraries, and tools required to implement the "Math Life" engine. The stack is chosen to balance high-performance mathematical computation with interactive visual control.
2. Core Language & Environment
Language: Python 3.10+
Environment: Virtual Environment (venv or conda) to isolate dependencies.
Concurrency: Python's threading and queue modules for managing the decoupling between the Evaluation Thread and the UI Thread.
3. Mathematical & Logic Stack
Computation: numpy
Usage: Vectorized mathematical operations for grid evaluation. Essential for performance (C-speed).
Genetic Programming: deap (Distributed Evolutionary Algorithms in Python)
Usage: Provides the robust framework for trees, crossover, mutation, and selection logic.
Neural Intelligence: pytorch
Usage: For the Meta-NN and Parametric Mutator (Grid 2 and Grid 3). It integrates natively with NumPy and provides the hooks for training on the SQL history.
4. Visual Stack (The Interface)
Primary Visualizer: pyqtgraph
Usage: Real-time, hardware-accelerated 3D plotting. Built on PyQt and OpenGL, it is the industry standard for high-frequency scientific data visualization.
UI Framework: PyQt6 (or PySide6)
Usage: Manages the application window, button controls for the 3 grids, and the overall GUI lifecycle.
Interactive Interface (The "Dashboard"): streamlit (Optional/Alternative)
Usage: If a standard PyQt window feels too rigid, streamlit can be used to wrap the engine in a browser-based dashboard for easier slider-controlled parameter tuning and real-time database querying.
5. Persistence & Data Stack
Database: sqlite3 (Built-in)
Usage: Relational storage for modules, combinations_log, and miracles.
Serialization: json (Built-in)
Usage: Storing the serialized AST tree structures.
6. Development & Deployment Tools
IDE: VS Code (with Python and Pylance extensions).
Version Control: git (to track experiment history).
Dependency Management: pip (standard requirement).
7. Library Summary Table
Library	Role	Why it was chosen
NumPy	Engine	Vectorized performance; standard for grid math.
PyQtGraph	Visuals	Fastest path from NumPy arrays to OpenGL 3D pixels.
PyQt6	Interface	Robust event loop management (keeps the window alive).
DEAP	Evolution	Standard library for genetic tree manipulation.
PyTorch	AI	Best-in-class for Meta-learning/Predictive modeling.
SQLite3	Memory	Zero-configuration persistence; built-in SQL support.
Status: This stack is final. Any deviation (e.g., using different visual libraries) must be approved as it risks breaking the rendering loop integrity defined in the Execution Logic Flow.