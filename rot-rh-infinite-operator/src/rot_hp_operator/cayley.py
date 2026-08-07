from __future__ import annotations
import numpy as np


def cayley_to_unit_circle(energies, eta: float = 1.0) -> np.ndarray:
    """
    Map real energies to the unit circle:
        z = (E - i eta)/(E + i eta).
    """
    if eta <= 0:
        raise ValueError("eta must be positive")
    e = np.asarray(energies, dtype=float)
    return (e - 1j * eta) / (e + 1j * eta)


def inverse_cayley(z, eta: float = 1.0) -> np.ndarray:
    if eta <= 0:
        raise ValueError("eta must be positive")
    z = np.asarray(z, dtype=complex)
    if np.any(np.isclose(z, 1.0)):
        raise ValueError("z=1 maps to infinite energy")
    return 1j * eta * (1 + z) / (1 - z)
