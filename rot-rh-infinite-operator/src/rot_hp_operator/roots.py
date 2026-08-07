from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Sequence
import csv
import numpy as np
from scipy.optimize import brentq

from .secular import SecularModel


@dataclass(frozen=True)
class ArithmeticRootSequence:
    energies: np.ndarray
    cutoff_label: str
    secular_model: str = "unspecified"
    uses_zeta_zeros_in_construction: bool = False

    def __post_init__(self):
        e = np.asarray(self.energies, dtype=float)
        if e.ndim != 1 or len(e) == 0:
            raise ValueError("energies must be a non-empty 1D array")
        if not np.all(np.isfinite(e)):
            raise ValueError("energies contain non-finite entries")
        object.__setattr__(self, "energies", e)

    @property
    def strictly_increasing(self) -> bool:
        return bool(np.all(np.diff(self.energies) > 0))

    @classmethod
    def from_csv(
        cls,
        path: str | Path,
        cutoff_label: str,
        column: str = "energy",
        secular_model: str = "root-file",
        uses_zeta_zeros_in_construction: bool = False,
    ) -> "ArithmeticRootSequence":
        rows = []
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if column not in (reader.fieldnames or []):
                raise ValueError(f"missing column {column!r}")
            for row in reader:
                rows.append(float(row[column]))
        return cls(
            np.asarray(rows, dtype=float),
            cutoff_label=cutoff_label,
            secular_model=secular_model,
            uses_zeta_zeros_in_construction=uses_zeta_zeros_in_construction,
        )

    def to_csv(self, path: str | Path) -> None:
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["index", "energy"])
            for i, e in enumerate(self.energies, 1):
                w.writerow([i, f"{e:.17g}"])


def scan_bracketed_roots(
    model: SecularModel,
    e_min: float,
    e_max: float,
    step: float,
    *,
    xtol: float = 1e-12,
    rtol: float = 1e-12,
    max_roots: int | None = None,
) -> ArithmeticRootSequence:
    """
    Scan for simple sign-changing roots of a real secular function.

    This method deliberately does not infer roots from reference zeta zeros.
    Tangential roots require a model-specific detector and are not silently
    guessed here.
    """
    if step <= 0 or e_max <= e_min:
        raise ValueError("require step > 0 and e_max > e_min")

    xs = np.arange(e_min, e_max + step, step, dtype=float)
    vals = np.array([model.value(x) for x in xs], dtype=float)
    roots: list[float] = []

    for i in range(len(xs) - 1):
        a, b = xs[i], xs[i + 1]
        fa, fb = vals[i], vals[i + 1]
        if not np.isfinite(fa) or not np.isfinite(fb):
            continue
        if fa == 0.0:
            root = a
        elif fa * fb < 0.0:
            root = brentq(model.value, a, b, xtol=xtol, rtol=rtol)
        else:
            continue

        if not roots or abs(root - roots[-1]) > 10 * xtol:
            roots.append(float(root))
            if max_roots is not None and len(roots) >= max_roots:
                break

    uses = bool(getattr(model, "uses_zeta_zeros_in_construction", False))
    name = str(getattr(model, "name", type(model).__name__))
    return ArithmeticRootSequence(
        energies=np.asarray(roots),
        cutoff_label=str(model.cutoff_label),
        secular_model=name,
        uses_zeta_zeros_in_construction=uses,
    )
