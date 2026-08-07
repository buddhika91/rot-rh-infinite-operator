from __future__ import annotations
from dataclasses import dataclass
from typing import Sequence
import numpy as np


@dataclass(frozen=True)
class SpectrumComparison:
    n: int
    rmse: float
    relative_rmse_percent: float
    max_abs_error: float
    mean_abs_error: float


def compare_spectra(candidate: Sequence[float], reference: Sequence[float]) -> SpectrumComparison:
    """
    Post-construction validation only.

    The reference spectrum must never be used to define the candidate when
    making a zero-free construction claim.
    """
    a = np.asarray(candidate, dtype=float)
    b = np.asarray(reference, dtype=float)
    n = min(len(a), len(b))
    if n == 0:
        raise ValueError("need at least one comparison point")
    d = a[:n] - b[:n]
    rmse = float(np.sqrt(np.mean(d * d)))
    scale = float(np.sqrt(np.mean(b[:n] * b[:n])))
    rel = 100.0 * rmse / scale if scale else float("inf")
    return SpectrumComparison(
        n=n,
        rmse=rmse,
        relative_rmse_percent=rel,
        max_abs_error=float(np.max(np.abs(d))),
        mean_abs_error=float(np.mean(np.abs(d))),
    )
