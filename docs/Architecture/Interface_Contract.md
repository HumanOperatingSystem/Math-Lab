Technical Design Document: Interface Contract
1. Scope and Purpose
This document defines the strict API boundaries between the computational modules, the simulation environment, and the persistence layer. These interfaces ensure architectural decoupling, allowing independent replacement of rendering or math engines without affecting system integrity.
2. Core Interface Definitions
2.1. INodeEvaluator
The interface for calculating mathematical values.
Method: evaluate(node: Node, grid: Tuple[np.ndarray, np.ndarray, np.ndarray], t: float) -> np.ndarray
Requirement: Must implement vectorized calculations using NumPy. The grid input consists of coordinate matrices (X, Y, Z).
2.2. IModuleRegistry
The interface for module storage and retrieval.
Method: add_component(component: OrganismModule) -> None
Method: get_top_k(type: str, k: int) -> List[OrganismModule]
Method: get_all_combinations() -> List[Tuple[str, str, str]]
Requirement: Must interface directly with the Persistence Schema.
2.3. IVisualizerAdapter
The interface for spatial mapping and rendering.
Method: render_grid(grid_id: int, data: List[Dict[str, np.ndarray]]) -> None
Requirement: Translates the abstract point-cloud output from the Node tree into the specific (x, y, z) offsets required by the visual grid system (Chaos, Library, or Miracle).
3. Data Transfer Objects (DTOs)
The systems shall communicate using standardized data structures:
ModuleDTO:
id: UUID
type: Enum(SKELETON, HEART, BRAIN)
tree_data: Dict (Serialized JSON tree structure)
fitness: float
SimulationStateDTO:
active_population: List[OrganismDTO]
generation_index: int
timestamp: float
4. Communication Protocol Rules
Layer Isolation: No component shall call the Visualizer directly. Logic components must only push data to the SimulationEngine.
Asynchronicity: The rendering loop and the calculation loop shall operate on distinct threads. The visualizer shall consume a "Snapshot" of the state, not the "Live" state.
Error Handling: Any Node calculation resulting in NaN or Inf must throw a ComputationOverflowException, which the SimulationManager must catch to terminate the lifecycle of that specific organism.
5. Constraint Enforcement
The GridManager shall act as the sole "Orchestrator" between the SimulationEngine and the Visualizer.
Components must be strictly validated against the System Ontology before being accepted into the IModuleRegistry.