from __future__ import annotations
import math
import numpy as np


def counting_function(energies, T: float) -> int:
    e = np.asarray(energies, dtype=float)
    return int(np.sum(e <= T))


def riemann_von_mangoldt_leading(T: float) -> float:
    """
    Leading smooth Riemann-von Mangoldt approximation:
        T/(2pi) log(T/(2pi)) - T/(2pi) + 7/8.

    This is a benchmark only. It does not identify a spectrum with zeta zeros.
    """
    if T <= 0:
        return 0.0
    return T / (2 * math.pi) * math.log(T / (2 * math.pi)) - T / (2 * math.pi) + 7 / 8
