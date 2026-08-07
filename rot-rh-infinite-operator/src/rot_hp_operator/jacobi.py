from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence
import numpy as np


@dataclass(frozen=True)
class JacobiRealization:
    diagonal: np.ndarray
    off_diagonal: np.ndarray
    matrix: np.ndarray

    def eigenvalues(self) -> np.ndarray:
        return np.linalg.eigvalsh(self.matrix)


def jacobi_from_discrete_measure(
    energies: Sequence[float],
    weights: Sequence[float] | None = None,
    dimension: int | None = None,
    *,
    tol: float = 1e-14,
) -> JacobiRealization:
    """
    Construct a finite Jacobi matrix from a positive discrete measure.

    Uses weighted Lanczos on the multiplication operator diag(E_j), starting
    from sqrt(weights). This is numerically preferable to raw high moments.
    """
    e = np.asarray(energies, dtype=float)
    if e.ndim != 1 or len(e) == 0:
        raise ValueError("energies must be a non-empty 1D sequence")
    if weights is None:
        w = np.ones_like(e) / len(e)
    else:
        w = np.asarray(weights, dtype=float)
        if w.shape != e.shape or np.any(w <= 0):
            raise ValueError("weights must be positive and match energies")
        w = w / np.sum(w)

    m = min(len(e), dimension or len(e))
    q = np.sqrt(w)
    q = q / np.linalg.norm(q)
    q_prev = np.zeros_like(q)
    beta_prev = 0.0

    alpha = []
    beta = []

    for k in range(m):
        z = e * q
        a = float(np.dot(q, z))
        z = z - a * q - beta_prev * q_prev

        # full reorthogonalization against the two recurrence directions is
        # sufficient in exact arithmetic; for this small finite routine we
        # remove roundoff against q and q_prev once more.
        z = z - np.dot(q, z) * q
        if k > 0:
            z = z - np.dot(q_prev, z) * q_prev

        alpha.append(a)
        if k == m - 1:
            break

        b = float(np.linalg.norm(z))
        if b <= tol:
            break
        beta.append(b)
        q_prev, q = q, z / b
        beta_prev = b

    d = np.asarray(alpha)
    od = np.asarray(beta)
    J = np.diag(d)
    if len(od):
        J += np.diag(od, 1) + np.diag(od, -1)
    return JacobiRealization(d, od, J)
