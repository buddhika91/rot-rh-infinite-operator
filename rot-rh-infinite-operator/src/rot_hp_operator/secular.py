from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Protocol, runtime_checkable


@runtime_checkable
class SecularModel(Protocol):
    """
    Contract for a fixed-cutoff arithmetic secular construction.

    A publishable implementation should compute `value(E)` entirely from the
    declared arithmetic input and must document whether any zeta-zero data are
    used. Root-finding belongs outside the model.
    """

    cutoff_label: str

    def value(self, E: float) -> float:
        ...


@dataclass
class CallableSecularModel:
    func: Callable[[float], float]
    cutoff_label: str
    name: str = "callable-secular-model"
    uses_zeta_zeros_in_construction: bool = False

    def value(self, E: float) -> float:
        return float(self.func(float(E)))
