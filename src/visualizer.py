import numpy as np
from typing import List, Dict, Any, Tuple

class VisualizerAdapter:
    """Translates abstract NumPy fields into OpenGL-compatible point clouds."""
    
    @staticmethod
    def field_to_point_cloud(field: np.ndarray, grid: Tuple[np.ndarray, np.ndarray, np.ndarray], threshold: float = 2.0) -> Tuple[np.ndarray, np.ndarray]:
        """
        Isosurface Filter: Only returns points where abs(field) < threshold.
        This sculpts the "skin" of the mathematical organism.
        """
        X, Y, Z = grid
        
        # 1. Isosurface Mask: Find points near the zero-crossing
        mask = np.abs(field) < threshold
        
        # Extract coordinates
        points = np.vstack([X[mask], Y[mask], Z[mask]]).T
        
        # 2. Proximity-based Intensity
        # Points closer to 0 are more intense (White/Yellow)
        raw_intensity = np.abs(field[mask])
        
        if len(raw_intensity) == 0:
            return np.empty((0, 3)), np.empty((0, 4))
            
        # Invert intensity: 0 becomes 1.0 (Bright), threshold becomes 0.0 (Faded)
        intensity = 1.0 - (raw_intensity / threshold)
        intensity = np.clip(intensity, 0, 1)
        
        # RGBA: White (1,1,1) for max intensity, Yellowish for mid, Fading to Black
        colors = np.zeros((len(intensity), 4))
        colors[:, 0] = 1.0       # Red
        colors[:, 1] = 1.0       # Green
        colors[:, 2] = intensity # Blue (R+G+B = White, R+G = Yellow)
        colors[:, 3] = intensity # Alpha (Fading)
        
        return points, colors
