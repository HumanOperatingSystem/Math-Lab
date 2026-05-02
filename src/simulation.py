import time
import uuid
from typing import List, Dict, Any
from .nodes import Node
from .organism import Organism
from .evaluator import NodeEvaluator
from .evolution import GrammarGuidedGenerator, MutationEngine
from .fitness import FitnessEvaluator
from .registry import ModuleRegistry

class SimulationEngine:
    """Manages the lifecycle, evaluation, and evolution of the population."""
    
    TICK_INTERVAL = 0.030 # 30ms

    def __init__(self, registry: ModuleRegistry, population_size: int = 27):
        self.registry = registry
        self.generator = GrammarGuidedGenerator()
        self.population: List[Organism] = []
        self.population_size = population_size
        self.generation = 0

    def spawn_initial_population(self):
        """Fills the Chaos Grid with exactly 27 diverse Organisms."""
        print(f"Spawning initial population of {self.population_size} organisms...")
        self.population = [] # Clear existing
        for i in range(self.population_size):
            s = self.generator.generate('SKELETON')
            h = self.generator.generate('HEART')
            b = self.generator.generate('BRAIN')

            org = Organism(s, h, b, uuid.uuid4().int, uuid.uuid4().int, uuid.uuid4().int)
            self.population.append(org)
            # print(f"Spawned Organism #{i+1}...")
        print("Initial population spawning complete.")


    def run_generation(self):
        """Executes one full evolutionary cycle."""
        self.generation += 1
        # Evolution logic will be updated next as part of lab implementation
        pass

    def run_headless(self, num_generations: int = 100):
        """Runs the simulation without GUI for verification."""
        print(f"Starting headless simulation for {num_generations} generations...")
        self.spawn_initial_population()
        
        for i in range(num_generations):
            self.run_generation()
            if i % 10 == 0:
                print(f"Generation {i} complete")
        print("Simulation complete.")
