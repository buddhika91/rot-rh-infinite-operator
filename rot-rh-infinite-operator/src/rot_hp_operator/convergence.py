from __future__ import annotations
from dataclasses import dataclass
from typing import Sequence
import numpy as np


@dataclass(frozen=True)
class ResolventConvergenceDiagnostic:
    n: int
    z: complex
    full_prefix_norm: float
    truncation_error_on_stored_prefix: float


def diagonal_resolvent_truncation_error(
    energies: Sequence[float],
    vector: Sequence[complex],
    n: int,
    z: complex = 1j,
) -> ResolventConvergenceDiagnostic:
    """
    Exact error on a stored finite prefix when the N-truncation is padded by
    zero outside the first N coordinates.
    """
    e = np.asarray(energies, dtype=float)
    v = np.asarray(vector, dtype=complex)
    if len(v) > len(e):
        raise ValueError("vector exceeds stored energy prefix")
    if n < 0 or n > len(v):
        raise ValueError("invalid truncation n")

    full = v / (e[: len(v)] - z)
    trunc = full.copy()
    trunc[n:] = 0.0
    err = np.linalg.norm(full - trunc)
    return ResolventConvergenceDiagnostic(
        n=n,
        z=z,
        full_prefix_norm=float(np.linalg.norm(full)),
        truncation_error_on_stored_prefix=float(err),
    )
