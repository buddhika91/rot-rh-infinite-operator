# Arithmetic Secular Model Interface

The missing project-specific component is deliberately isolated behind:

```python
class SecularModel(Protocol):
    cutoff_label: str
    def value(self, E: float) -> float: ...
```

A research implementation should additionally record:

- mathematical definition of \(S_X(E)\) or equivalent phase/scattering law;
- arithmetic inputs and cutoff definition;
- normalization conventions;
- proof or diagnostics of reality on the real \(E\)-axis;
- root simplicity/monotonic spectral-flow conditions if available;
- software/version hash;
- whether any zeta-zero ordinates were used anywhere in construction.

This repository does not invent an unpublished formula when the validated experimental law is unavailable in the current source context.
