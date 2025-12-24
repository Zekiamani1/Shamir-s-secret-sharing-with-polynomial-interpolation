import numpy as np
from typing import List, Tuple


class PolynomialInterpolation:
    """Polynomial Interpolation"""
    @staticmethod
    def interpolate(points: List[Tuple[int, int]]) -> List[float]:
        """
        do polynomial interpolation and calculate polynomial's coefficient
        Args:
            point: List of (x, y)
        Returns:
            Array of polynomial's coefficient [a0, a1, a2, ...]
        """
        n = len(points)
        
        # create interpolation matrix
        A = np.zeros((n, n))
        b = np.zeros(n)
        
        for i in range(n):
            x, y = points[i]
            b[i] = y
            for j in range(n):
                A[i][j] = pow(x, j)
                
        coefficients = np.linalg.solve(A, b)
        
        return coefficients.tolist()
