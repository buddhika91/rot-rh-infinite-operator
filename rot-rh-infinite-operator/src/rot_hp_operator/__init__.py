"""ROT–RH fixed-cutoff infinite arithmetic operator toolkit."""

from .operator import InfiniteDiagonalOperator, DomainError
from .secular import SecularModel, CallableSecularModel
from .roots import ArithmeticRootSequence, scan_bracketed_roots
from .jacobi import JacobiRealization, jacobi_from_discrete_measure
from .cayley import cayley_to_unit_circle, inverse_cayley
from .counting import counting_function, riemann_von_mangoldt_leading
from .validation import compare_spectra

__all__ = [
    "InfiniteDiagonalOperator",
    "DomainError",
    "SecularModel",
    "CallableSecularModel",
    "ArithmeticRootSequence",
    "scan_bracketed_roots",
    "JacobiRealization",
    "jacobi_from_discrete_measure",
    "cayley_to_unit_circle",
    "inverse_cayley",
    "counting_function",
    "riemann_von_mangoldt_leading",
    "compare_spectra",
]
