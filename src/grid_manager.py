import numpy as np
from typing import List, Tuple

class GridManager:
    """Manages spatial offsets for the 3x3x3 grid layout."""
    
    CELL_SIZE = 10.0
    GRID_WIDTH = 30.0 # 3 cells * 10 units

    def __init__(self):
        # Origins for each of the 27 cells in a 3x3x3 grid
        # Centered such that the whole 3x3x3 block is around (0,0,0) relative to its container
        self.offsets = self._calculate_offsets()

    def _calculate_offsets(self) -> List[Tuple[float, float, float]]:
        """Generates 27 centers for a 3x3x3 grid with 10-unit spacing."""
        offsets = []
        for index in range(27):
            # Using the specific logic requested:
            # offset_x = (index % 3) * 10
            # offset_y = ((index // 3) % 3) * 10
            # offset_z = (index // 9) * 10
            ox = (index % 3) * self.CELL_SIZE
            oy = ((index // 3) % 3) * self.CELL_SIZE
            oz = (index // 9) * self.CELL_SIZE
            
            # Center the 3x3x3 block by subtracting half the width (30/2 - 5 for center)
            # This makes the 30x30x30 block centered around (0,0,0) locally
            offsets.append((ox - 10.0, oy - 10.0, oz - 10.0))
        return offsets

    def get_global_offset(self, grid_index: int) -> Tuple[float, float, float]:
        """
        Returns the global offset for the 3 main grids:
        Grid 1 (Chaos): Left
        Grid 2 (Library): Center
        Grid 3 (Miracle): Right
        """
        spacing = 40.0 # Space between the 3x3x3 blocks
        if grid_index == 0: return (-spacing, 0, 0) # Chaos
        if grid_index == 1: return (0, 0, 0)        # Library
        if grid_index == 2: return (spacing, 0, 0)  # Miracle
        return (0, 0, 0)
