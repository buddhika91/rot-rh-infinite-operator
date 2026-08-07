# ROT–RH Infinite Arithmetic Operator

**Research status:** fixed-cutoff infinite self-adjoint operator construction; **not** a proof of the Riemann Hypothesis and **not yet** an identification of the genuine Hilbert–Pólya operator.

This repository packages the strongest rigorous intermediate result of the ROT–RH operator program:

\[
H_X e_n = E_{n,X} e_n,\qquad n\ge 1,
\]

acting on \(\ell^2(\mathbb N)\), where the real spectral levels \(E_{n,X}\) are produced by a fixed-cutoff arithmetic secular/scattering construction.

For each fixed arithmetic cutoff \(X\), once the secular roots are real, ordered, and unbounded,

\[
E_{1,X}<E_{2,X}<\cdots,\qquad E_{n,X}\to+\infty,
\]

the maximal diagonal realization

\[
D(H_X)=\left\{a\in\ell^2:\sum_{n\ge1} E_{n,X}^2|a_n|^2<\infty\right\}
\]

is self-adjoint with compact resolvent. Its canonical finite truncations converge to \(H_X\) in the strong-resolvent sense.

The repository also contains finite Jacobi and unit-circle/Cayley realizations, spectral counting diagnostics, and a strict separation between **proved operator facts**, **computational validation**, and **open Hilbert–Pólya obligations**.

## What is proved by the framework

Given a fixed-cutoff real root sequence \(E_{n,X}\to\infty\):

1. \(H_X\) is a densely defined self-adjoint operator on \(\ell^2(\mathbb N)\).
2. \((H_X-z)^{-1}\) is compact for \(z\notin\mathbb R\).
3. The spectrum is purely discrete and equals the supplied arithmetic root sequence.
4. Coordinate truncations \(H_{X,N}\) converge to \(H_X\) in strong resolvent sense.
5. Any positive finite spectral measure supported on the computed levels has a finite Jacobi realization.
6. The Cayley map sends the real spectral levels to the unit circle.

These statements do **not** assert

\[
E_{n,X}=\gamma_n,
\]

where \(\frac12+i\gamma_n\) are the nontrivial zeta zeros.

## Open obligations

The genuine Hilbert–Pólya identification still requires at least:

- a canonical cutoff-removal theorem \(H_X\to H\) as \(X\to\infty\);
- an exact spectral/characteristic identity tying the cutoff-independent operator to \(\Xi\), e.g. a rigorously defined regularized determinant identity;
- proof that the construction uses no Riemann-zero data in the operator definition;
- a proof that the resulting spectrum is exactly the Riemann-zero ordinate set.

Until those are established, the correct name is **infinite arithmetic spectral operator candidate**, not “the Hilbert–Pólya operator.”

## Repository layout

```text
rot-hp-infinite-operator/
├── pyproject.toml
├── README.md
├── LICENSE
├── CITATION.cff
├── src/rot_hp_operator/
│   ├── operator.py
│   ├── secular.py
│   ├── roots.py
│   ├── jacobi.py
│   ├── cayley.py
│   ├── convergence.py
│   ├── counting.py
│   ├── validation.py
│   └── io.py
├── examples/
│   ├── from_root_file.py
│   ├── custom_secular_model.py
│   └── finite_jacobi_demo.py
├── tests/
├── paper/
│   ├── main.tex
│   └── references.bib
└── data/
    └── example_roots.csv
```

## Installation

```bash
python -m pip install -e ".[dev]"
pytest
```

## Quick start: construct \(H_X\) from a validated arithmetic root file

```python
from rot_hp_operator import ArithmeticRootSequence, InfiniteDiagonalOperator

roots = ArithmeticRootSequence.from_csv(
    "data/example_roots.csv",
    cutoff_label="demo-X",
)

H = InfiniteDiagonalOperator(roots.energies)

print(H.is_strictly_increasing())
print(H.compact_resolvent_certificate())
print(H.resolvent_apply(1j, [1, 0.5, 0.25]))
```

The example root file is synthetic and exists only to exercise the code. **Replace it with roots produced by the validated arithmetic secular/scattering implementation.**

## Plug in the arithmetic secular law

The package intentionally does not hard-code an unverified experimental formula. Implement the `SecularModel` protocol:

```python
from rot_hp_operator.secular import SecularModel

class MyArithmeticModel:
    cutoff_label = "X=..."

    def value(self, E: float) -> float:
        ...
```

Then use the root scanner:

```python
from rot_hp_operator.roots import scan_bracketed_roots

roots = scan_bracketed_roots(
    model,
    e_min=0.0,
    e_max=500.0,
    step=0.02,
)
```

This keeps the operator theorem independent of changes in the experimental secular law.

## Strong-resolvent convergence

For the diagonal truncation \(P_N H_X P_N\), padded by zero outside the first \(N\) coordinates, the resolvent action is explicit. For a finitely supported vector \(v\), convergence is eventually exact on the support.

For general \(v\in\ell^2\),

\[
\|(H_{X,N}-z)^{-1}P_Nv-(H_X-z)^{-1}v\|^2
=
\sum_{n>N}\frac{|v_n|^2}{|E_{n,X}-z|^2}
\to 0.
\]

The package exposes this tail directly.

## Jacobi realization

For finite positive weights \(w_j\) on computed real spectral levels \(E_j\), `jacobi_from_discrete_measure` constructs a symmetric tridiagonal Jacobi matrix by a weighted Lanczos/Stieltjes procedure. This is an internally structured representation of the finite spectral measure rather than a diagonal encoding.

## Cayley/unitary realization

Real energies are mapped to the unit circle by

\[
z_n=\frac{E_n-i\eta}{E_n+i\eta},
\qquad \eta>0.
\]

The inverse map is

\[
E=i\eta\frac{1+z}{1-z}.
\]

This supplies the spectral data needed by unitary/CMV formulations.

## Reproducibility and claim discipline

Every exported result can carry a JSON manifest recording:

- arithmetic cutoff label;
- secular model name and version;
- root scan interval and tolerance;
- whether any zeta-zero data were used in construction;
- source-data hashes;
- number of roots;
- monotonicity/unboundedness diagnostics.

A publishable computational run should set

```json
"uses_zeta_zeros_in_construction": false
```

and separately record any post-construction comparison against known zeros.

## Suggested paper claim

> We construct, for each fixed arithmetic cutoff \(X\), an infinite-dimensional self-adjoint operator \(H_X\) whose discrete spectrum is generated by a specified arithmetic secular construction. We prove the operator-theoretic properties of the maximal realization and convergence of canonical finite truncations, develop equivalent finite Jacobi/unitary representations, and investigate—but do not assume—its relation to the nontrivial spectrum of the Riemann zeta function. Cutoff removal and exact Hilbert–Pólya identification remain open.

## What this repository deliberately does not claim

- It does not claim RH is proved.
- It does not identify the operator with the Hilbert–Pólya operator.
- It does not infer exact spectral equality from numerical RMSE.
- It does not silently use known zeta zeros to define the operator.
- It does not treat a diagonal operator alone as novel; the mathematical interest must come from the canonical arithmetic production of its spectrum and the associated structured realizations.

See [`paper/main.tex`](paper/main.tex) for a manuscript skeleton.
