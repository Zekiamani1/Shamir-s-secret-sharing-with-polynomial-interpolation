import random
import numpy as np
from typing import List, Tuple
from polynomial_interpolation import PolynomialInterpolation


class ShamirSecretSharing:
    """
    Implemented Shamir Secret Sharing
    """
    @staticmethod
    def generate_keys(secret: float, n: int, k: int) -> List[Tuple[float, float]]:
        """
        Generate N number of keys from secret
        
        Args:
            secret: the secret you want to hide
            n: number of keys
            k: minimum number of keys to reconstruct secret        
        Returns:
            List of (x, y) tuples representing keys
        """
        if k > n:
            raise ValueError("k can not be bigger than N")     
        if k < 2:
            raise ValueError("k has to be 2 or bigger")     
        # Generate random polynomial with degree of k-1 with a0 = secret
        coefficients = [secret]
        # Generate random coefficient
        for _ in range(k - 1):
            coeff = random.randint(1, 10000)
            coefficients.append(coeff) 
        keys = []
        for x in range(1, n + 1):
            y = sum(coefficients[i] * pow(x, i) for i in range(len(coefficients)))
            keys.append((x, float(y)))
        return keys
    
    @staticmethod
    def reconstruct_secret(keys: List[Tuple[float, float]]) -> float:
        """
        calculate secret based on keys and polynomial interpolation
        Args:
            keys: List of (x, y) tuples of keys
        
        Returns:
            the value of secret
        """
        # Solve polynomial
        coefficients = PolynomialInterpolation.interpolate(keys)
        secret = coefficients[0]
        return secret
