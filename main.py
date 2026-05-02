import sys
from PyQt6.QtWidgets import QApplication
from src.persistence import PersistenceManager
from src.registry import ModuleRegistry
from src.simulation import SimulationEngine
from src.integration import IntegrationManager
from src.evaluator import NodeEvaluator
from src.main_window import MathLifeWindow

def main():
    # Initialize Core Components
    persistence = PersistenceManager()
    registry = ModuleRegistry(persistence)
    evaluator = NodeEvaluator()
    
    # Initialize Engines
    simulation = SimulationEngine(registry, population_size=81) # 27 per module type
    simulation.spawn_initial_population()
    
    integration = IntegrationManager(registry, evaluator)
    
    # Launch GUI
    print("Starting GUI loop...")
    app = QApplication(sys.argv)
    window = MathLifeWindow(simulation)
    window.show()
    
    print("Engine Started. Initializing 3x3x3 Discovery Grids...")
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
