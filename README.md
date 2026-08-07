# ROT–RH Infinite Arithmetic Spectral Operator

> **Research status:** This repository implements a fixed-arithmetic-cutoff infinite self-adjoint spectral-operator framework motivated by the Hilbert–Pólya program. It does **not** claim a proof of the Riemann Hypothesis, does **not** yet prove that the constructed spectrum is exactly the non-trivial Riemann-zero spectrum, and does **not** yet establish a canonical arithmetic-cutoff limit.

---

## 1. Overview

The Hilbert–Pólya idea asks whether the imaginary parts of the non-trivial zeros of the Riemann zeta function can arise as the spectrum of a self-adjoint operator.

If the non-trivial zeros are written as

```math
\rho_n = \frac12 + i\gamma_n,
```

then the ideal Hilbert–Pólya construction would provide a self-adjoint operator `H` satisfying

```math
\sigma(H)=\{\gamma_n\}.
```

Self-adjointness would force the spectral parameters `\gamma_n` to be real. In a successful exact construction, this would place every corresponding zero on the critical line.

The purpose of this repository is narrower and mathematically separated into two questions:

1. **Can an arithmetic spectral construction produce a genuine infinite-dimensional self-adjoint operator?**
2. **Can that operator subsequently be proved to have exactly the Riemann-zero spectrum?**

This repository addresses the first question at **fixed arithmetic cutoff** and provides infrastructure for attacking the second.

For a fixed cutoff `X`, an arithmetic secular or scattering construction produces real spectral levels

```math
E_{1,X}<E_{2,X}<E_{3,X}<\cdots.
```

When the complete sequence exists and satisfies

```math
|E_{n,X}|\longrightarrow\infty,
```

we define

```math
H_X e_n = E_{n,X}e_n
```

on `\ell^2(\mathbb N)` with maximal domain

```math
D(H_X)
=
\left\{
a=(a_n)_{n\ge1}\in\ell^2(\mathbb N):
\sum_{n=1}^{\infty}E_{n,X}^{\,2}|a_n|^2<\infty
\right\}.
```

This is a genuine unbounded infinite-dimensional operator.

The central operator-theoretic result is:

```math
H_X=H_X^\ast.
```

If additionally `|E_{n,X}|\to\infty`, its resolvent is compact.

The unresolved Hilbert–Pólya problem is then pushed into the substantially harder statements

```math
H_X \xrightarrow[X\to\infty]{} H
```

and

```math
\sigma(H)=\{\gamma_n\}.
```

---

# 2. Claim boundary

The distinction between what is established by the framework and what remains conjectural is essential.

## Established operator theory

Given a complete real sequence

```math
E_{1,X},E_{2,X},\ldots
```

with

```math
|E_{n,X}|\to\infty,
```

the repository supports the following standard operator-theoretic conclusions:

- the maximal diagonal realization `H_X` is densely defined;
- `H_X` is self-adjoint;
- its spectrum is real;
- its resolvent is compact;
- its spectrum is discrete;
- its only finite-multiplicity accumulation is at infinity;
- canonical finite coordinate approximants converge to `H_X` in the strong-resolvent sense.

The code also supplies finite structured realizations through Jacobi matrices and a Cayley/unitary representation.

## Not established

The repository does **not** currently prove:

```math
E_{n,X}=\gamma_n,
```

or

```math
\lim_{X\to\infty}H_X=H_{\mathrm{HP}},
```

or an exact determinant identity such as

```math
\det_{\mathrm{reg}}
\left(
I-\frac{t^2}{H^2}
\right)
=
\frac{\Xi(t)}{\Xi(0)}.
```

Those are target statements.

Numerical agreement between candidate spectral levels and known Riemann zeros is treated only as **post-construction validation**, never as proof of spectral identity.

---

# 3. Why an infinite operator is non-trivial here

One can trivially define

```math
H_{\mathrm{trivial}}
=
\operatorname{diag}(\gamma_1,\gamma_2,\ldots)
```

if the Riemann zeros are already known.

That construction says nothing about the Riemann Hypothesis because it simply inserts the desired spectrum by hand.

The intended direction of the present program is instead

```math
\text{arithmetic data}
\longrightarrow
\text{secular/scattering law}
\longrightarrow
\{E_{n,X}\}
\longrightarrow
H_X.
```

Known zero ordinates may be used afterward to ask whether

```math
E_{n,X}\approx\gamma_n,
```

but they must not define the candidate operator if the construction is claimed to be zero-free.

Therefore the mathematical novelty cannot come merely from writing down a diagonal operator. It must come from proving that the spectral sequence is generated canonically by an independent arithmetic construction and that this construction has a meaningful infinite limit.

---

# 4. Arithmetic secular construction

The repository deliberately separates the operator theorem from the project-specific arithmetic secular law.

A fixed-cutoff model implements the interface

```python
class SecularModel(Protocol):
    cutoff_label: str

    def value(self, E: float) -> float:
        ...
```

The model supplies a real secular function

```math
F_X(E).
```

Candidate spectral levels are real roots satisfying

```math
F_X(E_{n,X})=0.
```

Equivalently, a scattering formulation may begin with a unitary matrix or operator-valued function

```math
U_X(E)
```

and impose a phase/secular condition such as

```math
\det U_X(E)=-1.
```

The exact arithmetic law must be documented independently of known Riemann zeros.

A publishable implementation should establish or numerically audit at least:

```math
F_X(E)\in\mathbb R
\qquad
(E\in\mathbb R),
```

the existence of real roots,

```math
E_{1,X}<E_{2,X}<\cdots,
```

and ultimately the unboundedness condition

```math
E_{n,X}\to\infty.
```

The root scanner in this repository detects sign-changing real roots without consulting a reference zero table.

---

# 5. The fixed-cutoff infinite operator

Let

```math
\mathcal H=\ell^2(\mathbb N)
```

with canonical orthonormal basis

```math
\{e_1,e_2,e_3,\ldots\}.
```

For fixed `X`, define

```math
H_X e_n=E_{n,X}e_n.
```

For a general vector

```math
a=\sum_{n=1}^{\infty}a_ne_n,
```

the formal action is

```math
H_Xa
=
\sum_{n=1}^{\infty}
E_{n,X}a_ne_n.
```

The correct maximal domain is therefore

```math
D(H_X)
=
\left\{
a\in\ell^2:
\sum_{n=1}^{\infty}
E_{n,X}^{\,2}|a_n|^2<\infty
\right\}.
```

This is the natural domain on which `H_Xa` remains square-summable.

---

# 6. Self-adjointness theorem

## Theorem

Suppose

```math
E_{n,X}\in\mathbb R
```

for every `n`. Then the maximal diagonal operator `H_X` is self-adjoint.

## Reason

For

```math
a,b\in D(H_X),
```

we have

```math
\langle H_Xa,b\rangle
=
\sum_n E_{n,X}a_n\overline{b_n}
```

and, because the spectral coefficients are real,

```math
\langle a,H_Xb\rangle
=
\sum_n a_n\overline{E_{n,X}b_n}
=
\sum_n E_{n,X}a_n\overline{b_n}.
```

Hence

```math
H_X\subseteq H_X^\ast.
```

The adjoint-domain condition requires

```math
(E_{n,X}a_n)_n\in\ell^2,
```

which is precisely

```math
\sum_nE_{n,X}^{\,2}|a_n|^2<\infty.
```

Therefore

```math
D(H_X^\ast)=D(H_X)
```

and

```math
H_X^\ast=H_X.
```

This gives a genuine self-adjoint infinite-dimensional operator for every fixed cutoff for which the required spectral sequence exists.

---

# 7. Compact resolvent

Take

```math
z\in\mathbb C\setminus\mathbb R.
```

Since `H_X` is self-adjoint, such `z` belongs to its resolvent set.

The resolvent acts diagonally:

```math
(H_X-z)^{-1}e_n
=
\frac{1}{E_{n,X}-z}e_n.
```

If

```math
|E_{n,X}|\to\infty,
```

then

```math
\frac{1}{E_{n,X}-z}\to0.
```

Define finite-rank resolvent truncations

```math
R_{X,N}(z)
=
\sum_{n=1}^{N}
\frac{1}{E_{n,X}-z}
|e_n\rangle\langle e_n|.
```

Then

```math
\left\|
(H_X-z)^{-1}-R_{X,N}(z)
\right\|
=
\sup_{n>N}
\frac{1}{|E_{n,X}-z|}
\longrightarrow0.
```

Therefore the full resolvent is a norm limit of finite-rank operators and is compact:

```math
(H_X-z)^{-1}\in\mathcal K(\ell^2).
```

Consequently, `H_X` has discrete real spectrum.

---

# 8. Finite approximants and the infinite-depth limit

Let

```math
P_N
```

be the orthogonal projection onto

```math
\operatorname{span}\{e_1,\ldots,e_N\}.
```

The canonical finite spectral approximation is

```math
H_{X,N}
=
\operatorname{diag}
(E_{1,X},\ldots,E_{N,X}).
```

For a vector

```math
v=(v_1,v_2,\ldots)\in\ell^2
```

and non-real `z`,

```math
(H_X-z)^{-1}v
=
\left(
\frac{v_n}{E_{n,X}-z}
\right)_{n\ge1}.
```

The embedded finite approximation retains the first `N` coordinates. Hence

```math
\left\|
(H_{X,N}-z)^{-1}P_Nv
-
(H_X-z)^{-1}v
\right\|^2
=
\sum_{n>N}
\frac{|v_n|^2}{|E_{n,X}-z|^2}.
```

Because `v\in\ell^2`, the right-hand side tends to zero.

Thus

```math
H_{X,N}
\xrightarrow[N\to\infty]{\mathrm{s.r.}}
H_X
```

in the canonical embedded strong-resolvent sense.

This distinction is important:

```math
N\to\infty
```

is the **spectral-depth limit**, while

```math
X\to\infty
```

is the still-open **arithmetic-cutoff limit**.

The repository handles the first. The second is part of the unresolved Hilbert–Pólya program.

---

# 9. Two different infinities

The construction contains two logically independent limiting processes.

## Spectral depth

For fixed arithmetic cutoff `X`,

```math
H_{X,N}\longrightarrow H_X
\qquad
(N\to\infty).
```

This is the infinite-dimensional operator limit.

## Arithmetic cutoff

The much harder question is whether there exists a canonical operator `H` satisfying

```math
H_X\longrightarrow H
\qquad
(X\to\infty)
```

in a useful topology, for example strong-resolvent or norm-resolvent convergence.

A complete Hilbert–Pólya construction would need the arithmetic dependence to stabilize in a mathematically controlled way.

The repository therefore never equates “infinite-dimensional at fixed `X`” with “cutoff-independent Hilbert–Pólya operator.”

---

# 10. Jacobi realization

The diagonal representation is useful for proving self-adjointness, but a structured tridiagonal representation contains more spectral information.

Given finite real levels

```math
E_1,\ldots,E_N
```

and positive weights

```math
w_1,\ldots,w_N,
\qquad
\sum_jw_j=1,
```

define the discrete measure

```math
\mu_N
=
\sum_{j=1}^{N}
w_j\delta_{E_j}.
```

Multiplication by energy in

```math
L^2(\mu_N)
```

can be tridiagonalized in the orthogonal-polynomial basis.

This produces a Jacobi matrix

```math
J_N
=
\begin{pmatrix}
a_0 & b_0 & 0 & 0 & \cdots\\
b_0 & a_1 & b_1 & 0 & \cdots\\
0 & b_1 & a_2 & b_2 & \ddots\\
0 & 0 & b_2 & a_3 & \ddots\\
\vdots & \vdots & \ddots & \ddots & \ddots
\end{pmatrix},
```

with

```math
a_n\in\mathbb R,
\qquad
b_n>0
```

before termination.

The repository constructs this representation using weighted Lanczos/Stieltjes orthogonalization rather than unstable raw high-order moment inversion.

---

# 11. Orthogonal-polynomial recurrence

The Jacobi coefficients define orthogonal polynomials satisfying

```math
E\,p_n(E)
=
b_n p_{n+1}(E)
+
a_n p_n(E)
+
b_{n-1}p_{n-1}(E).
```

This gives the spectral construction a recursive nearest-neighbor form.

In operator language,

```math
J e_n
=
b_{n-1}e_{n-1}
+
a_ne_n
+
b_ne_{n+1}.
```

This representation is potentially more informative than a diagonal operator because the sequences

```math
\{a_n\},
\qquad
\{b_n\}
```

encode the spectral measure recursively.

A future exact arithmetic theory would ideally derive these coefficients directly from arithmetic data rather than reconstructing them only after numerical root generation.

---

# 12. Weyl function and continued fraction

For a Jacobi operator `J`, define its Weyl function

```math
m(z)
=
\langle e_0,(J-z)^{-1}e_0\rangle.
```

For a positive spectral measure,

```math
m(z)
=
\int_{\mathbb R}
\frac{d\mu(E)}{E-z}.
```

The Jacobi recurrence gives the continued fraction

```math
m(z)
=
\cfrac{-1}{
z-a_0-
\cfrac{b_0^2}{
z-a_1-
\cfrac{b_1^2}{
z-a_2-\ddots
}
}
}.
```

This is one reason the S-fraction/Jacobi route is attractive.

An eventual exact identification could potentially proceed by proving that the arithmetic Weyl function equals a canonical analytic function derived from `\Xi`.

Schematically:

```math
m_{\mathrm{arith}}(z)
=
m_{\Xi}(z).
```

If such an identity uniquely determines the spectral measure, it would give a much stronger route to spectral identification than finite-zero fitting.

---

# 13. Cayley transform and unitary formulation

A self-adjoint spectral parameter can be transferred to the unit circle by a Cayley transform.

For `\eta>0`,

```math
z
=
\frac{E-i\eta}{E+i\eta}.
```

For real `E`,

```math
|z|=1.
```

The inverse transformation is

```math
E
=
i\eta\frac{1+z}{1-z}.
```

Thus a real self-adjoint spectrum corresponds to unit-circle spectral data.

This provides a bridge between:

```math
\text{self-adjoint/Jacobi formulation}
```

and

```math
\text{unitary/CMV/scattering formulation}.
```

The repository implements the spectral Cayley transformation directly.

A full infinite CMV construction would additionally require a positive unit-circle measure and its Verblunsky coefficients.

---

# 14. Scattering interpretation

The operator program can also be viewed through phase evolution.

Suppose arithmetic input determines a unitary scattering object

```math
U_X(E).
```

Its eigenvalues have the form

```math
e^{i\theta_j(E)}.
```

A secular condition selects energies at which one or more eigenphases satisfy a prescribed resonance condition.

For example,

```math
\det U_X(E)=-1
```

is equivalent to a total phase condition modulo `2\pi`.

The conceptual chain is then

```math
\text{prime/arithmetic input}
\rightarrow
\text{phase evolution}
\rightarrow
\text{secular crossing}
\rightarrow
E_{n,X}
\rightarrow
H_X.
```

Positive spectral flow would be especially useful because it can provide ordered simple roots.

The exact scattering law is intentionally left behind the `SecularModel` abstraction until its validated formula is inserted.

---

# 15. Spectral counting

For a candidate spectrum define

```math
N_X(T)
=
\#\{n:E_{n,X}\le T\}.
```

Any genuine Hilbert–Pólya operator must reproduce the asymptotic density of the non-trivial Riemann zeros.

The leading smooth Riemann–von Mangoldt counting expression is

```math
N_{\mathrm{RvM}}(T)
=
\frac{T}{2\pi}
\log\left(\frac{T}{2\pi}\right)
-
\frac{T}{2\pi}
+
\frac78.
```

Therefore an important structural benchmark is

```math
N_X(T)
\stackrel{?}{\sim}
N_{\mathrm{RvM}}(T).
```

Matching several low zeros is much weaker than reproducing the correct global counting law.

The repository includes this counting benchmark.

---

# 16. Numerical comparison with Riemann zeros

A candidate sequence may be compared after construction with reference ordinates

```math
\gamma_1,\ldots,\gamma_N.
```

For errors

```math
\Delta_n
=
E_n-\gamma_n,
```

the ordinary RMSE is

```math
\operatorname{RMSE}
=
\sqrt{
\frac1N
\sum_{n=1}^{N}
\Delta_n^2
}.
```

The code also reports a scale-normalized relative RMSE:

```math
\operatorname{relative\ RMSE}
=
100
\frac{
\sqrt{\frac1N\sum_n(E_n-\gamma_n)^2}
}{
\sqrt{\frac1N\sum_n\gamma_n^2}
}.
```

These statistics measure approximation quality only.

No finite RMSE, however small, establishes

```math
E_n=\gamma_n
```

for all `n`.

Exact Hilbert–Pólya identification requires an analytic theorem.

---

# 17. Zero-free construction discipline

A computational experiment should distinguish **construction data** from **validation data**.

The desired pipeline is

```math
\boxed{
\text{arithmetic input}
\rightarrow
F_X(E)
\rightarrow
\{E_{n,X}\}
\rightarrow
H_X
}
```

followed only afterward by

```math
\boxed{
\{E_{n,X}\}
\longleftrightarrow
\{\gamma_n\}
\quad\text{for validation}.
}
```

Reference zero ordinates should not be used to:

- fit secular coefficients;
- select a root branch;
- tune a cutoff specifically to minimize zero error;
- determine missing roots;
- define Jacobi coefficients;
- construct the operator;
- choose among candidate models solely by zero RMSE,

if the resulting model is described as zero-free.

The repository records a `uses_zeta_zeros_in_construction` flag so this distinction is explicit.

---

# 18. Relation to the ROT program

The broader Recursive Observation Theory motivation suggests interpreting the spectral construction as a recursive equilibrium process.

At a conceptual level,

```math
\text{arithmetic information}
\rightarrow
\text{recursive phase transport}
\rightarrow
\text{spectral equilibrium}
\rightarrow
E_n.
```

The useful mathematical content of that interpretation must ultimately appear as explicit operator coefficients, kernels, transfer laws, positivity statements, or convergence theorems.

Accordingly, the present repository does not require ROT terminology for its core operator theorems. The fixed-cutoff self-adjointness and resolvent results stand independently.

ROT-inspired structures become mathematically relevant only when they generate or constrain the arithmetic secular law, Jacobi coefficients, scattering evolution, or cutoff-removal mechanism.

---

# 19. Theta-kernel stability program

A parallel analytic route in the project studies the exact Riemann theta kernel.

A standard theta-kernel representation uses

```math
\Phi(u)
=
\sum_{n\ge1}\Phi_n(u),
```

with mode structure of the form

```math
\Phi_n(u)
=
\left(
2\pi^2n^4e^{9u/2}
-
3\pi n^2e^{5u/2}
\right)
e^{-\pi n^2e^{2u}}.
```

Introduce the logarithmic derivative

```math
p(u)
=
-\frac{\Phi'(u)}{\Phi(u)}.
```

For symmetric endpoints around `x`, define the secant slope

```math
m_x(h)
=
\frac{p(x+h)-p(x-h)}{2h}.
```

A stability quantity investigated in the operator program reduces to monotonicity of

```math
h^2+\frac{1}{m_x(h)}.
```

The target inequality is

```math
\frac{d}{dh}
\left(
h^2+\frac1{m_x(h)}
\right)
\ge0.
```

An equivalent numerator form is

```math
p(x+h)-p(x-h)
+
h
\left[
\left(p(x+h)-p(x-h)\right)^2
-
p'(x+h)
-
p'(x-h)
\right]
\ge0.
```

Near `h=0`, Taylor expansion gives a local stability coefficient involving

```math
6p'(x)^2-p'''(x).
```

Specifically, the corresponding symmetric numerator has leading behavior of the form

```math
R(x+h,x-h)
=
\frac{2h^3}{3}
\left(
6p'(x)^2-p'''(x)
\right)
+
O(h^5).
```

This explains why large positive and negative mode contributions can cancel near the diagonal before leaving a much smaller stability residual.

The current computational evidence motivates a proof strategy based on:

```math
\text{small }h
\quad\Rightarrow\quad
\text{Taylor/curvature control},
```

```math
\text{moderate/large }h
\quad\Rightarrow\quad
\text{explicit finite-mode dominance},
```

and

```math
n\ge4
\quad\Rightarrow\quad
\text{super-exponential theta-tail bounds}.
```

This is an active analytic program, not yet a theorem establishing Hilbert–Pólya identification.

---

# 20. Three-mode finite core

Using

```math
X=e^{2x},
\qquad
r=e^{2h},
```

the relevant characteristic domain is

```math
X\ge r\ge1.
```

The first three theta modes define a finite core

```math
\Phi_{1:3}
=
\Phi_1+\Phi_2+\Phi_3.
```

The associated stability numerator decomposes into mode-pair contributions

```math
\mathcal N_{1:3}
=
\sum_{m=1}^{3}
\sum_{n=1}^{3}
T_{mn}.
```

The computational investigation indicates that positivity does not arise from simple termwise positivity:

```math
T_{mn}+T_{nm}
```

can be negative for some pairs.

Instead, near `h=0`, structural cancellations occur among the pair terms, while the total finite core remains positive on the tested characteristic domain.

This motivates proving the finite core as a whole rather than trying to force a positive-semidefinite `3\times3` Gram decomposition that the data do not support.

The remaining analytic goal is a rigorous inequality of the form

```math
\mathcal N_{1:3}(x,h)>0
```

on the full required domain, together with a rigorous estimate showing that the `n\ge4` tail cannot overturn the positive margin.

---

# 21. Why the theta program could matter for the operator

The theta analysis is not itself the infinite operator.

Its possible importance is as a positivity/globalization mechanism.

A successful Hilbert–Pólya construction needs more than accurate finite spectra. It needs analytic control ensuring that the spectral object survives the infinite arithmetic limit and remains compatible with a positive/self-adjoint structure.

The theta-kernel program is therefore being investigated as a possible source of:

- positivity;
- monotonic spectral flow;
- Pick/Herglotz structure;
- Stieltjes positivity;
- control of a Weyl function;
- exclusion of pathological branches;
- a canonical limiting spectral measure.

The exact bridge from these inequalities to the final operator still has to be proved.

---

# 22. Desired cutoff-independent operator

The fixed-cutoff family is

```math
\{H_X\}_{X}.
```

The next major theorem would establish an operator `H` such that

```math
H_X
\xrightarrow[X\to\infty]{\mathrm{s.r.}}
H.
```

Strong-resolvent convergence would imply meaningful convergence of spectral projections away from problematic boundaries and would provide a natural infinite arithmetic operator.

A stronger result would be norm-resolvent convergence:

```math
\left\|
(H_X-z)^{-1}
-
(H-z)^{-1}
\right\|
\to0.
```

At present, cutoff smoothing and Abel/Fejér-style regularization are candidate mechanisms rather than completed theorems.

---

# 23. Exact spectral identification

Constructing a cutoff-independent self-adjoint `H` would still not complete the Hilbert–Pólya program.

One must prove

```math
\sigma(H)=\{\gamma_n\}.
```

A particularly strong route would be an exact characteristic-function identity.

For a symmetric spectrum `\{\pm E_n\}`, one hopes for a regularized product analogous to

```math
\frac{\Xi(t)}{\Xi(0)}
=
\prod_{n}
\left(
1-\frac{t^2}{\gamma_n^2}
\right)
```

with the appropriate canonical-product interpretation.

The operator target would then be

```math
\det_{\mathrm{reg}}
\left(
I-\frac{t^2}{H^2}
\right)
=
\frac{\Xi(t)}{\Xi(0)}.
```

If `H` were independently constructed and self-adjoint, and this identity were proved without assuming RH, then its spectral zeros would have to occur at real `t`.

That is the type of theorem needed for a genuine Hilbert–Pólya proof.

The identity is currently a target, not a result of this repository.

---

# 24. Alternative Weyl-function identification

Instead of a determinant, one may try to identify the Weyl function.

If

```math
m_H(z)
=
\langle e_0,(H-z)^{-1}e_0\rangle
```

can be derived from arithmetic data and independently shown to equal an exact `\Xi`-associated Herglotz function

```math
m_\Xi(z),
```

then uniqueness of the Herglotz representation could identify the spectral measure.

Schematically,

```math
m_H(z)=m_\Xi(z)
```

would imply equality of the corresponding measures under suitable hypotheses.

This is one motivation for the Jacobi/Stieltjes/Pick components of the wider research program.

---

# 25. Repository architecture

```text
rot-hp-infinite-operator/
├── README.md
├── LICENSE
├── CITATION.cff
├── RESEARCH_STATUS.json
├── pyproject.toml
│
├── src/
│   └── rot_hp_operator/
│       ├── __init__.py
│       ├── operator.py
│       ├── secular.py
│       ├── roots.py
│       ├── jacobi.py
│       ├── cayley.py
│       ├── convergence.py
│       ├── counting.py
│       ├── validation.py
│       └── io.py
│
├── examples/
│   ├── from_root_file.py
│   ├── custom_secular_model.py
│   └── finite_jacobi_demo.py
│
├── tests/
│   ├── test_operator.py
│   ├── test_roots.py
│   ├── test_jacobi.py
│   ├── test_cayley.py
│   └── test_validation.py
│
├── data/
│   ├── README.md
│   └── example_roots.csv
│
├── docs/
│   ├── CLAIMS.md
│   ├── ARITHMETIC_MODEL_INTERFACE.md
│   └── PUBLICATION_CHECKLIST.md
│
└── paper/
    ├── main.tex
    └── references.bib
```

---

# 26. `operator.py`

`operator.py` implements the represented fixed-cutoff operator.

The core object is:

```python
InfiniteDiagonalOperator
```

It stores a computed finite prefix of the intended infinite spectral sequence and exposes:

- monotonicity diagnostics;
- positivity diagnostics;
- finite-support operator application;
- represented graph norm;
- resolvent application;
- finite diagonal truncations;
- resolvent-tail bounds;
- a compact-resolvent theorem certificate.

The implementation deliberately distinguishes finite-prefix diagnostics from infinite-sequence theorems.

For example, observing that the last several stored energies increase does **not** prove

```math
E_n\to\infty.
```

That must be established analytically or by a separate theorem about the secular construction.

---

# 27. `secular.py`

This module defines the boundary between the general operator framework and the project-specific arithmetic law.

The protocol is intentionally minimal:

```python
class SecularModel(Protocol):
    cutoff_label: str

    def value(self, E: float) -> float:
        ...
```

A concrete research model should ideally expose additional provenance:

```python
name
version
cutoff_label
uses_zeta_zeros_in_construction
```

and should document the mathematical formula from which `value(E)` is computed.

The repository does not substitute an invented formula when the validated arithmetic model is unavailable.

---

# 28. `roots.py`

`roots.py` contains:

```python
ArithmeticRootSequence
```

and

```python
scan_bracketed_roots(...)
```

The scanner evaluates the secular model on a real grid and uses bracketed root solving when a sign change is detected.

For a bracket

```math
F_X(a)F_X(b)<0,
```

continuity implies at least one root in `(a,b)`.

Brent's method then refines the root.

The scanner intentionally does not use known Riemann zeros as root seeds.

A limitation is that pure sign-change scanning can miss tangential even-multiplicity roots. If the final secular theorem allows such roots, a model-specific detector must be added rather than silently assuming they do not occur.

---

# 29. `jacobi.py`

The Jacobi module constructs a finite tridiagonal realization from a positive discrete spectral measure.

Given diagonal multiplication

```math
M_E
=
\operatorname{diag}(E_1,\ldots,E_N)
```

and starting vector

```math
q_0
=
(\sqrt{w_1},\ldots,\sqrt{w_N})^T,
```

Lanczos iteration generates coefficients

```math
a_k
=
\langle q_k,M_Eq_k\rangle
```

and

```math
b_k
=
\|r_k\|.
```

The resulting tridiagonal matrix is real symmetric.

This gives a finite structured operator with the same spectral-measure information seen from the chosen cyclic vector.

---

# 30. `cayley.py`

This module maps self-adjoint spectral data to unit-circle spectral data:

```python
z = cayley_to_unit_circle(E, eta)
```

using

```math
z
=
\frac{E-i\eta}{E+i\eta}.
```

It also implements the inverse transformation.

The transformation is exact up to floating-point precision.

---

# 31. `convergence.py`

This module computes finite-prefix strong-resolvent diagnostics.

For stored energies and a represented vector, it evaluates the exact finite-prefix tail

```math
\sum_{n>N}
\frac{|v_n|^2}{|E_n-z|^2}.
```

This makes the strong-resolvent convergence argument numerically visible.

It should not be confused with the unresolved `X\to\infty` convergence problem.

---

# 32. `counting.py`

The counting module supplies:

```python
counting_function(energies, T)
```

and the leading smooth Riemann–von Mangoldt benchmark.

The purpose is to test whether a candidate spectrum has the correct large-scale density, not merely whether several low levels happen to be close to known zeros.

---

# 33. `validation.py`

This module performs post-construction spectral comparisons.

It reports:

- RMSE;
- relative RMSE;
- maximum absolute error;
- mean absolute error.

The module is logically downstream of operator construction.

The correct workflow is:

```math
\text{construct candidate}
\rightarrow
\text{freeze candidate}
\rightarrow
\text{compare with reference}.
```

---

# 34. Installation

Clone the repository and install it in editable mode:

```bash
git clone <repository-url>
cd rot-hp-infinite-operator
python -m pip install -e ".[dev]"
```

Run the tests:

```bash
pytest
```

---

# 35. Quick start from a root file

Suppose a validated arithmetic calculation has generated

```text
data/arithmetic_roots.csv
```

with a column called `energy`.

```python
from rot_hp_operator import (
    ArithmeticRootSequence,
    InfiniteDiagonalOperator,
)

roots = ArithmeticRootSequence.from_csv(
    "data/arithmetic_roots.csv",
    cutoff_label="X=8000",
    uses_zeta_zeros_in_construction=False,
)

H = InfiniteDiagonalOperator(roots.energies)

print("levels:", len(H))
print("strictly increasing:", H.is_strictly_increasing())
print(H.compact_resolvent_certificate())
```

The Python object contains a finite represented prefix.

The mathematical infinite operator is defined by the complete sequence supplied by the underlying arithmetic construction.

---

# 36. Creating a secular model

A new arithmetic model can be added without changing the operator framework.

```python
from rot_hp_operator.secular import CallableSecularModel

model = CallableSecularModel(
    func=my_arithmetic_secular_function,
    cutoff_label="X=8000",
    name="my-arithmetic-model-v1",
    uses_zeta_zeros_in_construction=False,
)
```

Then scan for real roots:

```python
from rot_hp_operator.roots import scan_bracketed_roots

roots = scan_bracketed_roots(
    model,
    e_min=0.0,
    e_max=500.0,
    step=0.01,
    xtol=1e-12,
    rtol=1e-12,
)
```

The root sequence can then be passed directly into `InfiniteDiagonalOperator`.

---

# 37. Building a finite Jacobi realization

```python
import numpy as np

from rot_hp_operator import jacobi_from_discrete_measure

weights = np.ones(len(roots.energies))

J = jacobi_from_discrete_measure(
    roots.energies,
    weights=weights,
    dimension=64,
)

print(J.diagonal)
print(J.off_diagonal)
print(J.matrix)
```

The Jacobi matrix is symmetric:

```math
J_N=J_N^T.
```

Its finite eigenvalues can be inspected with:

```python
print(J.eigenvalues())
```

---

# 38. Cayley transformation

```python
from rot_hp_operator import cayley_to_unit_circle

z = cayley_to_unit_circle(roots.energies)

print(abs(z))
```

For exact real input,

```math
|z_n|=1.
```

This is useful for unitary and CMV experiments.

---

# 39. Resolvent calculation

For a non-real spectral parameter, for example

```math
z=i,
```

the resolvent is explicit.

```python
v = [1.0, 0.5, 0.25]

out = H.resolvent_apply(1j, v)

print(out)
```

Mathematically,

```math
[(H_X-i)^{-1}v]_n
=
\frac{v_n}{E_{n,X}-i}.
```

---

# 40. Reproducibility manifest

A research run should record enough information to reconstruct the candidate independently.

Recommended metadata include:

```json
{
  "cutoff_label": "X=...",
  "secular_model": "...",
  "secular_model_version": "...",
  "root_scan_min": 0.0,
  "root_scan_max": 500.0,
  "root_scan_step": 0.01,
  "root_tolerance": 1e-12,
  "uses_zeta_zeros_in_construction": false,
  "arithmetic_source_sha256": "...",
  "number_of_roots": 100
}
```

The repository contains SHA-256 and manifest-writing helpers.

---

# 41. Recommended theorem structure for publication

A paper based on this codebase should separate assumptions from conclusions.

## Assumption A: arithmetic root generation

For each fixed `X`, the independently defined arithmetic secular law produces a sequence

```math
E_{1,X}<E_{2,X}<\cdots
```

of real roots.

## Assumption B: unboundedness

```math
E_{n,X}\to\infty.
```

## Theorem 1: self-adjointness

The maximal multiplication operator

```math
H_Xe_n=E_{n,X}e_n
```

is self-adjoint.

## Theorem 2: compact resolvent

Under Assumption B,

```math
(H_X-z)^{-1}
```

is compact for non-real `z`.

## Theorem 3: finite-depth convergence

The canonical coordinate truncations converge to `H_X` in strong-resolvent sense.

## Computational section

Only after those statements should the paper report numerical comparisons with the Riemann spectrum.

This prevents numerical spectral agreement from being confused with the proof of operator existence.

---

# 42. Stronger result still needed at fixed cutoff

For the fixed-cutoff construction to be genuinely compelling mathematically, the project should prove from the explicit arithmetic secular law that:

```math
F_X(E)
```

has infinitely many real roots,

```math
E_{1,X}<E_{2,X}<\cdots,
```

and

```math
E_{n,X}\to\infty.
```

If those properties are merely inferred from a finite numerical scan, then the infinite operator remains conditional on the continuation of the root sequence.

Accordingly, the code distinguishes an **operator theorem conditional on the complete sequence** from finite-prefix evidence.

---

# 43. Globalization problem

The main operator-level barrier is the removal of `X`.

A successful theorem might have the form:

> There exists a self-adjoint operator `H` such that for every `z\in\mathbb C\setminus\mathbb R`,

```math
(H_X-z)^{-1}
\longrightarrow
(H-z)^{-1}
```

strongly as `X\to\infty`.

An even stronger statement would be

```math
\left\|
(H_X-z)^{-1}
-
(H-z)^{-1}
\right\|
\to0.
```

The numerical program has explored smoothing/regularization because raw arithmetic cutoff dependence can oscillate.

Any final proof must show that the regularization is canonical and does not encode information from the target zero spectrum.

---

# 44. Exact Hilbert–Pólya endpoint

The desired endpoint is an independently defined self-adjoint operator `H` satisfying all of the following:

```math
H=H^\ast,
```

```math
(H-z)^{-1}\ \text{compact},
```

```math
\sigma(H)=\{\pm\gamma_n\},
```

and preferably an exact analytic identity tying its spectral determinant or Weyl function to `\Xi`.

At that point self-adjointness would force all spectral ordinates to be real.

But until exact spectral equality is proved, the current object should be called an **arithmetic Hilbert–Pólya candidate** or **infinite arithmetic spectral operator**, not the Hilbert–Pólya operator itself.

---

# 45. Current research roadmap

The highest-value remaining tasks are:

1. **Insert and freeze the exact validated arithmetic secular/scattering law.**
2. **Prove infinitely many real fixed-cutoff roots.**
3. **Prove `E_{n,X}\to\infty`.**
4. **Derive structured infinite Jacobi/CMV data directly from arithmetic input if possible.**
5. **Prove a canonical `X\to\infty` operator limit.**
6. **Complete the theta/secant positivity theorem if it supplies the required global positivity.**
7. **Establish an exact Weyl-function or regularized-determinant identity with `\Xi`.**
8. **Only then claim exact Hilbert–Pólya identification.**

The project should prioritize these theorem-level steps over reducing finite-zero RMSE by additional parameter fitting.

---

# 46. Research status matrix

| Component | Status |
|---|---|
| Fixed finite arithmetic spectral computations | Implemented experimentally |
| Real root-sequence interface | Implemented |
| Infinite maximal diagonal operator definition | Implemented |
| Self-adjointness theorem for real complete sequence | Established |
| Compact resolvent for `|E_n|\to\infty` | Established |
| Finite-depth strong-resolvent convergence | Established |
| Finite Jacobi realization | Implemented |
| Cayley/unitary spectral mapping | Implemented |
| Counting-function benchmark | Implemented |
| Post-construction RMSE comparison | Implemented |
| Exact project-specific arithmetic secular law in this generic package | To be inserted/frozen |
| Proof of infinitely many arithmetic roots | Open |
| Proof of fixed-cutoff root unboundedness from secular law | Open unless separately supplied |
| Canonical `X\to\infty` operator limit | Open |
| Exact Weyl function `= \Xi`-associated function | Open |
| Exact spectral determinant `= \Xi/\Xi(0)` | Open |
| Spectrum exactly equals Riemann-zero ordinates | Open |
| Riemann Hypothesis | Not proved |

---

# 47. Testing

Run:

```bash
pytest -q
```

The included tests cover:

- diagonal operator application;
- resolvent calculation;
- secular root scanning on a toy model;
- Jacobi symmetry;
- Cayley round-trip;
- spectral-comparison utilities.

The toy secular model and synthetic root file are software tests only and carry no number-theoretic claim.

---

# 48. Example data warning

`data/example_roots.csv` contains synthetic monotonically increasing values.

It exists solely so the package can be executed immediately.

It is **not** a Riemann-zero dataset and is **not** evidence for the operator hypothesis.

For a real research run, replace it with output from the frozen arithmetic secular implementation and preserve the construction manifest.

---

# 49. Citation

If this repository is used in research, cite the associated software and manuscript.

See:

```text
CITATION.cff
```

The repository should receive a version tag and permanent archive identifier before formal publication.

---

# 50. License

The code is released under the MIT License unless otherwise specified.

See:

```text
LICENSE
```

---

# 51. Final perspective

The principal achievement represented by this codebase is not a numerical fit to a list of zeros.

It is the separation of the Hilbert–Pólya problem into a sequence of mathematically testable stages:

```math
\boxed{
\text{arithmetic law}
\rightarrow
\text{real spectral sequence}
\rightarrow
\text{infinite self-adjoint }H_X
\rightarrow
\text{cutoff-independent }H
\rightarrow
\text{exact }\Xi\text{ identification}
}
```

At fixed arithmetic cutoff, the operator-theoretic step is clean once the complete real unbounded root sequence has been established.

The decisive unresolved work is therefore no longer merely “build a large matrix.”

It is to prove that the arithmetic construction possesses the required infinite real spectrum, remove the arithmetic cutoff canonically, and establish an exact analytic identity between the resulting self-adjoint spectral object and the Riemann `\Xi` function.

That is the standard by which this candidate should ultimately be judged.
# ROT–RH Infinite Arithmetic Spectral Operator

> **Research status:** This repository implements a fixed-arithmetic-cutoff infinite self-adjoint spectral-operator framework motivated by the Hilbert–Pólya program. It does **not** claim a proof of the Riemann Hypothesis, does **not** yet prove that the constructed spectrum is exactly the non-trivial Riemann-zero spectrum, and does **not** yet establish a canonical arithmetic-cutoff limit.

---

## 1. Overview

The Hilbert–Pólya idea asks whether the imaginary parts of the non-trivial zeros of the Riemann zeta function can arise as the spectrum of a self-adjoint operator.

If the non-trivial zeros are written as

```math
\rho_n = \frac12 + i\gamma_n,
```

then the ideal Hilbert–Pólya construction would provide a self-adjoint operator `H` satisfying

```math
\sigma(H)=\{\gamma_n\}.
```

Self-adjointness would force the spectral parameters `\gamma_n` to be real. In a successful exact construction, this would place every corresponding zero on the critical line.

The purpose of this repository is narrower and mathematically separated into two questions:

1. **Can an arithmetic spectral construction produce a genuine infinite-dimensional self-adjoint operator?**
2. **Can that operator subsequently be proved to have exactly the Riemann-zero spectrum?**

This repository addresses the first question at **fixed arithmetic cutoff** and provides infrastructure for attacking the second.

For a fixed cutoff `X`, an arithmetic secular or scattering construction produces real spectral levels

```math
E_{1,X}<E_{2,X}<E_{3,X}<\cdots.
```

When the complete sequence exists and satisfies

```math
|E_{n,X}|\longrightarrow\infty,
```

we define

```math
H_X e_n = E_{n,X}e_n
```

on `\ell^2(\mathbb N)` with maximal domain

```math
D(H_X)
=
\left\{
a=(a_n)_{n\ge1}\in\ell^2(\mathbb N):
\sum_{n=1}^{\infty}E_{n,X}^{\,2}|a_n|^2<\infty
\right\}.
```

This is a genuine unbounded infinite-dimensional operator.

The central operator-theoretic result is:

```math
H_X=H_X^\ast.
```

If additionally `|E_{n,X}|\to\infty`, its resolvent is compact.

The unresolved Hilbert–Pólya problem is then pushed into the substantially harder statements

```math
H_X \xrightarrow[X\to\infty]{} H
```

and

```math
\sigma(H)=\{\gamma_n\}.
```

---

# 2. Claim boundary

The distinction between what is established by the framework and what remains conjectural is essential.

## Established operator theory

Given a complete real sequence

```math
E_{1,X},E_{2,X},\ldots
```

with

```math
|E_{n,X}|\to\infty,
```

the repository supports the following standard operator-theoretic conclusions:

- the maximal diagonal realization `H_X` is densely defined;
- `H_X` is self-adjoint;
- its spectrum is real;
- its resolvent is compact;
- its spectrum is discrete;
- its only finite-multiplicity accumulation is at infinity;
- canonical finite coordinate approximants converge to `H_X` in the strong-resolvent sense.

The code also supplies finite structured realizations through Jacobi matrices and a Cayley/unitary representation.

## Not established

The repository does **not** currently prove:

```math
E_{n,X}=\gamma_n,
```

or

```math
\lim_{X\to\infty}H_X=H_{\mathrm{HP}},
```

or an exact determinant identity such as

```math
\det_{\mathrm{reg}}
\left(
I-\frac{t^2}{H^2}
\right)
=
\frac{\Xi(t)}{\Xi(0)}.
```

Those are target statements.

Numerical agreement between candidate spectral levels and known Riemann zeros is treated only as **post-construction validation**, never as proof of spectral identity.

---

# 3. Why an infinite operator is non-trivial here

One can trivially define

```math
H_{\mathrm{trivial}}
=
\operatorname{diag}(\gamma_1,\gamma_2,\ldots)
```

if the Riemann zeros are already known.

That construction says nothing about the Riemann Hypothesis because it simply inserts the desired spectrum by hand.

The intended direction of the present program is instead

```math
\text{arithmetic data}
\longrightarrow
\text{secular/scattering law}
\longrightarrow
\{E_{n,X}\}
\longrightarrow
H_X.
```

Known zero ordinates may be used afterward to ask whether

```math
E_{n,X}\approx\gamma_n,
```

but they must not define the candidate operator if the construction is claimed to be zero-free.

Therefore the mathematical novelty cannot come merely from writing down a diagonal operator. It must come from proving that the spectral sequence is generated canonically by an independent arithmetic construction and that this construction has a meaningful infinite limit.

---

# 4. Arithmetic secular construction

The repository deliberately separates the operator theorem from the project-specific arithmetic secular law.

A fixed-cutoff model implements the interface

```python
class SecularModel(Protocol):
    cutoff_label: str

    def value(self, E: float) -> float:
        ...
```

The model supplies a real secular function

```math
F_X(E).
```

Candidate spectral levels are real roots satisfying

```math
F_X(E_{n,X})=0.
```

Equivalently, a scattering formulation may begin with a unitary matrix or operator-valued function

```math
U_X(E)
```

and impose a phase/secular condition such as

```math
\det U_X(E)=-1.
```

The exact arithmetic law must be documented independently of known Riemann zeros.

A publishable implementation should establish or numerically audit at least:

```math
F_X(E)\in\mathbb R
\qquad
(E\in\mathbb R),
```

the existence of real roots,

```math
E_{1,X}<E_{2,X}<\cdots,
```

and ultimately the unboundedness condition

```math
E_{n,X}\to\infty.
```

The root scanner in this repository detects sign-changing real roots without consulting a reference zero table.

---

# 5. The fixed-cutoff infinite operator

Let

```math
\mathcal H=\ell^2(\mathbb N)
```

with canonical orthonormal basis

```math
\{e_1,e_2,e_3,\ldots\}.
```

For fixed `X`, define

```math
H_X e_n=E_{n,X}e_n.
```

For a general vector

```math
a=\sum_{n=1}^{\infty}a_ne_n,
```

the formal action is

```math
H_Xa
=
\sum_{n=1}^{\infty}
E_{n,X}a_ne_n.
```

The correct maximal domain is therefore

```math
D(H_X)
=
\left\{
a\in\ell^2:
\sum_{n=1}^{\infty}
E_{n,X}^{\,2}|a_n|^2<\infty
\right\}.
```

This is the natural domain on which `H_Xa` remains square-summable.

---

# 6. Self-adjointness theorem

## Theorem

Suppose

```math
E_{n,X}\in\mathbb R
```

for every `n`. Then the maximal diagonal operator `H_X` is self-adjoint.

## Reason

For

```math
a,b\in D(H_X),
```

we have

```math
\langle H_Xa,b\rangle
=
\sum_n E_{n,X}a_n\overline{b_n}
```

and, because the spectral coefficients are real,

```math
\langle a,H_Xb\rangle
=
\sum_n a_n\overline{E_{n,X}b_n}
=
\sum_n E_{n,X}a_n\overline{b_n}.
```

Hence

```math
H_X\subseteq H_X^\ast.
```

The adjoint-domain condition requires

```math
(E_{n,X}a_n)_n\in\ell^2,
```

which is precisely

```math
\sum_nE_{n,X}^{\,2}|a_n|^2<\infty.
```

Therefore

```math
D(H_X^\ast)=D(H_X)
```

and

```math
H_X^\ast=H_X.
```

This gives a genuine self-adjoint infinite-dimensional operator for every fixed cutoff for which the required spectral sequence exists.

---

# 7. Compact resolvent

Take

```math
z\in\mathbb C\setminus\mathbb R.
```

Since `H_X` is self-adjoint, such `z` belongs to its resolvent set.

The resolvent acts diagonally:

```math
(H_X-z)^{-1}e_n
=
\frac{1}{E_{n,X}-z}e_n.
```

If

```math
|E_{n,X}|\to\infty,
```

then

```math
\frac{1}{E_{n,X}-z}\to0.
```

Define finite-rank resolvent truncations

```math
R_{X,N}(z)
=
\sum_{n=1}^{N}
\frac{1}{E_{n,X}-z}
|e_n\rangle\langle e_n|.
```

Then

```math
\left\|
(H_X-z)^{-1}-R_{X,N}(z)
\right\|
=
\sup_{n>N}
\frac{1}{|E_{n,X}-z|}
\longrightarrow0.
```

Therefore the full resolvent is a norm limit of finite-rank operators and is compact:

```math
(H_X-z)^{-1}\in\mathcal K(\ell^2).
```

Consequently, `H_X` has discrete real spectrum.

---

# 8. Finite approximants and the infinite-depth limit

Let

```math
P_N
```

be the orthogonal projection onto

```math
\operatorname{span}\{e_1,\ldots,e_N\}.
```

The canonical finite spectral approximation is

```math
H_{X,N}
=
\operatorname{diag}
(E_{1,X},\ldots,E_{N,X}).
```

For a vector

```math
v=(v_1,v_2,\ldots)\in\ell^2
```

and non-real `z`,

```math
(H_X-z)^{-1}v
=
\left(
\frac{v_n}{E_{n,X}-z}
\right)_{n\ge1}.
```

The embedded finite approximation retains the first `N` coordinates. Hence

```math
\left\|
(H_{X,N}-z)^{-1}P_Nv
-
(H_X-z)^{-1}v
\right\|^2
=
\sum_{n>N}
\frac{|v_n|^2}{|E_{n,X}-z|^2}.
```

Because `v\in\ell^2`, the right-hand side tends to zero.

Thus

```math
H_{X,N}
\xrightarrow[N\to\infty]{\mathrm{s.r.}}
H_X
```

in the canonical embedded strong-resolvent sense.

This distinction is important:

```math
N\to\infty
```

is the **spectral-depth limit**, while

```math
X\to\infty
```

is the still-open **arithmetic-cutoff limit**.

The repository handles the first. The second is part of the unresolved Hilbert–Pólya program.

---

# 9. Two different infinities

The construction contains two logically independent limiting processes.

## Spectral depth

For fixed arithmetic cutoff `X`,

```math
H_{X,N}\longrightarrow H_X
\qquad
(N\to\infty).
```

This is the infinite-dimensional operator limit.

## Arithmetic cutoff

The much harder question is whether there exists a canonical operator `H` satisfying

```math
H_X\longrightarrow H
\qquad
(X\to\infty)
```

in a useful topology, for example strong-resolvent or norm-resolvent convergence.

A complete Hilbert–Pólya construction would need the arithmetic dependence to stabilize in a mathematically controlled way.

The repository therefore never equates “infinite-dimensional at fixed `X`” with “cutoff-independent Hilbert–Pólya operator.”

---

# 10. Jacobi realization

The diagonal representation is useful for proving self-adjointness, but a structured tridiagonal representation contains more spectral information.

Given finite real levels

```math
E_1,\ldots,E_N
```

and positive weights

```math
w_1,\ldots,w_N,
\qquad
\sum_jw_j=1,
```

define the discrete measure

```math
\mu_N
=
\sum_{j=1}^{N}
w_j\delta_{E_j}.
```

Multiplication by energy in

```math
L^2(\mu_N)
```

can be tridiagonalized in the orthogonal-polynomial basis.

This produces a Jacobi matrix

```math
J_N
=
\begin{pmatrix}
a_0 & b_0 & 0 & 0 & \cdots\\
b_0 & a_1 & b_1 & 0 & \cdots\\
0 & b_1 & a_2 & b_2 & \ddots\\
0 & 0 & b_2 & a_3 & \ddots\\
\vdots & \vdots & \ddots & \ddots & \ddots
\end{pmatrix},
```

with

```math
a_n\in\mathbb R,
\qquad
b_n>0
```

before termination.

The repository constructs this representation using weighted Lanczos/Stieltjes orthogonalization rather than unstable raw high-order moment inversion.

---

# 11. Orthogonal-polynomial recurrence

The Jacobi coefficients define orthogonal polynomials satisfying

```math
E\,p_n(E)
=
b_n p_{n+1}(E)
+
a_n p_n(E)
+
b_{n-1}p_{n-1}(E).
```

This gives the spectral construction a recursive nearest-neighbor form.

In operator language,

```math
J e_n
=
b_{n-1}e_{n-1}
+
a_ne_n
+
b_ne_{n+1}.
```

This representation is potentially more informative than a diagonal operator because the sequences

```math
\{a_n\},
\qquad
\{b_n\}
```

encode the spectral measure recursively.

A future exact arithmetic theory would ideally derive these coefficients directly from arithmetic data rather than reconstructing them only after numerical root generation.

---

# 12. Weyl function and continued fraction

For a Jacobi operator `J`, define its Weyl function

```math
m(z)
=
\langle e_0,(J-z)^{-1}e_0\rangle.
```

For a positive spectral measure,

```math
m(z)
=
\int_{\mathbb R}
\frac{d\mu(E)}{E-z}.
```

The Jacobi recurrence gives the continued fraction

```math
m(z)
=
\cfrac{-1}{
z-a_0-
\cfrac{b_0^2}{
z-a_1-
\cfrac{b_1^2}{
z-a_2-\ddots
}
}
}.
```

This is one reason the S-fraction/Jacobi route is attractive.

An eventual exact identification could potentially proceed by proving that the arithmetic Weyl function equals a canonical analytic function derived from `\Xi`.

Schematically:

```math
m_{\mathrm{arith}}(z)
=
m_{\Xi}(z).
```

If such an identity uniquely determines the spectral measure, it would give a much stronger route to spectral identification than finite-zero fitting.

---

# 13. Cayley transform and unitary formulation

A self-adjoint spectral parameter can be transferred to the unit circle by a Cayley transform.

For `\eta>0`,

```math
z
=
\frac{E-i\eta}{E+i\eta}.
```

For real `E`,

```math
|z|=1.
```

The inverse transformation is

```math
E
=
i\eta\frac{1+z}{1-z}.
```

Thus a real self-adjoint spectrum corresponds to unit-circle spectral data.

This provides a bridge between:

```math
\text{self-adjoint/Jacobi formulation}
```

and

```math
\text{unitary/CMV/scattering formulation}.
```

The repository implements the spectral Cayley transformation directly.

A full infinite CMV construction would additionally require a positive unit-circle measure and its Verblunsky coefficients.

---

# 14. Scattering interpretation

The operator program can also be viewed through phase evolution.

Suppose arithmetic input determines a unitary scattering object

```math
U_X(E).
```

Its eigenvalues have the form

```math
e^{i\theta_j(E)}.
```

A secular condition selects energies at which one or more eigenphases satisfy a prescribed resonance condition.

For example,

```math
\det U_X(E)=-1
```

is equivalent to a total phase condition modulo `2\pi`.

The conceptual chain is then

```math
\text{prime/arithmetic input}
\rightarrow
\text{phase evolution}
\rightarrow
\text{secular crossing}
\rightarrow
E_{n,X}
\rightarrow
H_X.
```

Positive spectral flow would be especially useful because it can provide ordered simple roots.

The exact scattering law is intentionally left behind the `SecularModel` abstraction until its validated formula is inserted.

---

# 15. Spectral counting

For a candidate spectrum define

```math
N_X(T)
=
\#\{n:E_{n,X}\le T\}.
```

Any genuine Hilbert–Pólya operator must reproduce the asymptotic density of the non-trivial Riemann zeros.

The leading smooth Riemann–von Mangoldt counting expression is

```math
N_{\mathrm{RvM}}(T)
=
\frac{T}{2\pi}
\log\left(\frac{T}{2\pi}\right)
-
\frac{T}{2\pi}
+
\frac78.
```

Therefore an important structural benchmark is

```math
N_X(T)
\stackrel{?}{\sim}
N_{\mathrm{RvM}}(T).
```

Matching several low zeros is much weaker than reproducing the correct global counting law.

The repository includes this counting benchmark.

---

# 16. Numerical comparison with Riemann zeros

A candidate sequence may be compared after construction with reference ordinates

```math
\gamma_1,\ldots,\gamma_N.
```

For errors

```math
\Delta_n
=
E_n-\gamma_n,
```

the ordinary RMSE is

```math
\operatorname{RMSE}
=
\sqrt{
\frac1N
\sum_{n=1}^{N}
\Delta_n^2
}.
```

The code also reports a scale-normalized relative RMSE:

```math
\operatorname{relative\ RMSE}
=
100
\frac{
\sqrt{\frac1N\sum_n(E_n-\gamma_n)^2}
}{
\sqrt{\frac1N\sum_n\gamma_n^2}
}.
```

These statistics measure approximation quality only.

No finite RMSE, however small, establishes

```math
E_n=\gamma_n
```

for all `n`.

Exact Hilbert–Pólya identification requires an analytic theorem.

---

# 17. Zero-free construction discipline

A computational experiment should distinguish **construction data** from **validation data**.

The desired pipeline is

```math
\boxed{
\text{arithmetic input}
\rightarrow
F_X(E)
\rightarrow
\{E_{n,X}\}
\rightarrow
H_X
}
```

followed only afterward by

```math
\boxed{
\{E_{n,X}\}
\longleftrightarrow
\{\gamma_n\}
\quad\text{for validation}.
}
```

Reference zero ordinates should not be used to:

- fit secular coefficients;
- select a root branch;
- tune a cutoff specifically to minimize zero error;
- determine missing roots;
- define Jacobi coefficients;
- construct the operator;
- choose among candidate models solely by zero RMSE,

if the resulting model is described as zero-free.

The repository records a `uses_zeta_zeros_in_construction` flag so this distinction is explicit.

---

# 18. Relation to the ROT program

The broader Recursive Observation Theory motivation suggests interpreting the spectral construction as a recursive equilibrium process.

At a conceptual level,

```math
\text{arithmetic information}
\rightarrow
\text{recursive phase transport}
\rightarrow
\text{spectral equilibrium}
\rightarrow
E_n.
```

The useful mathematical content of that interpretation must ultimately appear as explicit operator coefficients, kernels, transfer laws, positivity statements, or convergence theorems.

Accordingly, the present repository does not require ROT terminology for its core operator theorems. The fixed-cutoff self-adjointness and resolvent results stand independently.

ROT-inspired structures become mathematically relevant only when they generate or constrain the arithmetic secular law, Jacobi coefficients, scattering evolution, or cutoff-removal mechanism.

---

# 19. Theta-kernel stability program

A parallel analytic route in the project studies the exact Riemann theta kernel.

A standard theta-kernel representation uses

```math
\Phi(u)
=
\sum_{n\ge1}\Phi_n(u),
```

with mode structure of the form

```math
\Phi_n(u)
=
\left(
2\pi^2n^4e^{9u/2}
-
3\pi n^2e^{5u/2}
\right)
e^{-\pi n^2e^{2u}}.
```

Introduce the logarithmic derivative

```math
p(u)
=
-\frac{\Phi'(u)}{\Phi(u)}.
```

For symmetric endpoints around `x`, define the secant slope

```math
m_x(h)
=
\frac{p(x+h)-p(x-h)}{2h}.
```

A stability quantity investigated in the operator program reduces to monotonicity of

```math
h^2+\frac{1}{m_x(h)}.
```

The target inequality is

```math
\frac{d}{dh}
\left(
h^2+\frac1{m_x(h)}
\right)
\ge0.
```

An equivalent numerator form is

```math
p(x+h)-p(x-h)
+
h
\left[
\left(p(x+h)-p(x-h)\right)^2
-
p'(x+h)
-
p'(x-h)
\right]
\ge0.
```

Near `h=0`, Taylor expansion gives a local stability coefficient involving

```math
6p'(x)^2-p'''(x).
```

Specifically, the corresponding symmetric numerator has leading behavior of the form

```math
R(x+h,x-h)
=
\frac{2h^3}{3}
\left(
6p'(x)^2-p'''(x)
\right)
+
O(h^5).
```

This explains why large positive and negative mode contributions can cancel near the diagonal before leaving a much smaller stability residual.

The current computational evidence motivates a proof strategy based on:

```math
\text{small }h
\quad\Rightarrow\quad
\text{Taylor/curvature control},
```

```math
\text{moderate/large }h
\quad\Rightarrow\quad
\text{explicit finite-mode dominance},
```

and

```math
n\ge4
\quad\Rightarrow\quad
\text{super-exponential theta-tail bounds}.
```

This is an active analytic program, not yet a theorem establishing Hilbert–Pólya identification.

---

# 20. Three-mode finite core

Using

```math
X=e^{2x},
\qquad
r=e^{2h},
```

the relevant characteristic domain is

```math
X\ge r\ge1.
```

The first three theta modes define a finite core

```math
\Phi_{1:3}
=
\Phi_1+\Phi_2+\Phi_3.
```

The associated stability numerator decomposes into mode-pair contributions

```math
\mathcal N_{1:3}
=
\sum_{m=1}^{3}
\sum_{n=1}^{3}
T_{mn}.
```

The computational investigation indicates that positivity does not arise from simple termwise positivity:

```math
T_{mn}+T_{nm}
```

can be negative for some pairs.

Instead, near `h=0`, structural cancellations occur among the pair terms, while the total finite core remains positive on the tested characteristic domain.

This motivates proving the finite core as a whole rather than trying to force a positive-semidefinite `3\times3` Gram decomposition that the data do not support.

The remaining analytic goal is a rigorous inequality of the form

```math
\mathcal N_{1:3}(x,h)>0
```

on the full required domain, together with a rigorous estimate showing that the `n\ge4` tail cannot overturn the positive margin.

---

# 21. Why the theta program could matter for the operator

The theta analysis is not itself the infinite operator.

Its possible importance is as a positivity/globalization mechanism.

A successful Hilbert–Pólya construction needs more than accurate finite spectra. It needs analytic control ensuring that the spectral object survives the infinite arithmetic limit and remains compatible with a positive/self-adjoint structure.

The theta-kernel program is therefore being investigated as a possible source of:

- positivity;
- monotonic spectral flow;
- Pick/Herglotz structure;
- Stieltjes positivity;
- control of a Weyl function;
- exclusion of pathological branches;
- a canonical limiting spectral measure.

The exact bridge from these inequalities to the final operator still has to be proved.

---

# 22. Desired cutoff-independent operator

The fixed-cutoff family is

```math
\{H_X\}_{X}.
```

The next major theorem would establish an operator `H` such that

```math
H_X
\xrightarrow[X\to\infty]{\mathrm{s.r.}}
H.
```

Strong-resolvent convergence would imply meaningful convergence of spectral projections away from problematic boundaries and would provide a natural infinite arithmetic operator.

A stronger result would be norm-resolvent convergence:

```math
\left\|
(H_X-z)^{-1}
-
(H-z)^{-1}
\right\|
\to0.
```

At present, cutoff smoothing and Abel/Fejér-style regularization are candidate mechanisms rather than completed theorems.

---

# 23. Exact spectral identification

Constructing a cutoff-independent self-adjoint `H` would still not complete the Hilbert–Pólya program.

One must prove

```math
\sigma(H)=\{\gamma_n\}.
```

A particularly strong route would be an exact characteristic-function identity.

For a symmetric spectrum `\{\pm E_n\}`, one hopes for a regularized product analogous to

```math
\frac{\Xi(t)}{\Xi(0)}
=
\prod_{n}
\left(
1-\frac{t^2}{\gamma_n^2}
\right)
```

with the appropriate canonical-product interpretation.

The operator target would then be

```math
\det_{\mathrm{reg}}
\left(
I-\frac{t^2}{H^2}
\right)
=
\frac{\Xi(t)}{\Xi(0)}.
```

If `H` were independently constructed and self-adjoint, and this identity were proved without assuming RH, then its spectral zeros would have to occur at real `t`.

That is the type of theorem needed for a genuine Hilbert–Pólya proof.

The identity is currently a target, not a result of this repository.

---

# 24. Alternative Weyl-function identification

Instead of a determinant, one may try to identify the Weyl function.

If

```math
m_H(z)
=
\langle e_0,(H-z)^{-1}e_0\rangle
```

can be derived from arithmetic data and independently shown to equal an exact `\Xi`-associated Herglotz function

```math
m_\Xi(z),
```

then uniqueness of the Herglotz representation could identify the spectral measure.

Schematically,

```math
m_H(z)=m_\Xi(z)
```

would imply equality of the corresponding measures under suitable hypotheses.

This is one motivation for the Jacobi/Stieltjes/Pick components of the wider research program.

---

# 25. Repository architecture

```text
rot-hp-infinite-operator/
├── README.md
├── LICENSE
├── CITATION.cff
├── RESEARCH_STATUS.json
├── pyproject.toml
│
├── src/
│   └── rot_hp_operator/
│       ├── __init__.py
│       ├── operator.py
│       ├── secular.py
│       ├── roots.py
│       ├── jacobi.py
│       ├── cayley.py
│       ├── convergence.py
│       ├── counting.py
│       ├── validation.py
│       └── io.py
│
├── examples/
│   ├── from_root_file.py
│   ├── custom_secular_model.py
│   └── finite_jacobi_demo.py
│
├── tests/
│   ├── test_operator.py
│   ├── test_roots.py
│   ├── test_jacobi.py
│   ├── test_cayley.py
│   └── test_validation.py
│
├── data/
│   ├── README.md
│   └── example_roots.csv
│
├── docs/
│   ├── CLAIMS.md
│   ├── ARITHMETIC_MODEL_INTERFACE.md
│   └── PUBLICATION_CHECKLIST.md
│
└── paper/
    ├── main.tex
    └── references.bib
```

---

# 26. `operator.py`

`operator.py` implements the represented fixed-cutoff operator.

The core object is:

```python
InfiniteDiagonalOperator
```

It stores a computed finite prefix of the intended infinite spectral sequence and exposes:

- monotonicity diagnostics;
- positivity diagnostics;
- finite-support operator application;
- represented graph norm;
- resolvent application;
- finite diagonal truncations;
- resolvent-tail bounds;
- a compact-resolvent theorem certificate.

The implementation deliberately distinguishes finite-prefix diagnostics from infinite-sequence theorems.

For example, observing that the last several stored energies increase does **not** prove

```math
E_n\to\infty.
```

That must be established analytically or by a separate theorem about the secular construction.

---

# 27. `secular.py`

This module defines the boundary between the general operator framework and the project-specific arithmetic law.

The protocol is intentionally minimal:

```python
class SecularModel(Protocol):
    cutoff_label: str

    def value(self, E: float) -> float:
        ...
```

A concrete research model should ideally expose additional provenance:

```python
name
version
cutoff_label
uses_zeta_zeros_in_construction
```

and should document the mathematical formula from which `value(E)` is computed.

The repository does not substitute an invented formula when the validated arithmetic model is unavailable.

---

# 28. `roots.py`

`roots.py` contains:

```python
ArithmeticRootSequence
```

and

```python
scan_bracketed_roots(...)
```

The scanner evaluates the secular model on a real grid and uses bracketed root solving when a sign change is detected.

For a bracket

```math
F_X(a)F_X(b)<0,
```

continuity implies at least one root in `(a,b)`.

Brent's method then refines the root.

The scanner intentionally does not use known Riemann zeros as root seeds.

A limitation is that pure sign-change scanning can miss tangential even-multiplicity roots. If the final secular theorem allows such roots, a model-specific detector must be added rather than silently assuming they do not occur.

---

# 29. `jacobi.py`

The Jacobi module constructs a finite tridiagonal realization from a positive discrete spectral measure.

Given diagonal multiplication

```math
M_E
=
\operatorname{diag}(E_1,\ldots,E_N)
```

and starting vector

```math
q_0
=
(\sqrt{w_1},\ldots,\sqrt{w_N})^T,
```

Lanczos iteration generates coefficients

```math
a_k
=
\langle q_k,M_Eq_k\rangle
```

and

```math
b_k
=
\|r_k\|.
```

The resulting tridiagonal matrix is real symmetric.

This gives a finite structured operator with the same spectral-measure information seen from the chosen cyclic vector.

---

# 30. `cayley.py`

This module maps self-adjoint spectral data to unit-circle spectral data:

```python
z = cayley_to_unit_circle(E, eta)
```

using

```math
z
=
\frac{E-i\eta}{E+i\eta}.
```

It also implements the inverse transformation.

The transformation is exact up to floating-point precision.

---

# 31. `convergence.py`

This module computes finite-prefix strong-resolvent diagnostics.

For stored energies and a represented vector, it evaluates the exact finite-prefix tail

```math
\sum_{n>N}
\frac{|v_n|^2}{|E_n-z|^2}.
```

This makes the strong-resolvent convergence argument numerically visible.

It should not be confused with the unresolved `X\to\infty` convergence problem.

---

# 32. `counting.py`

The counting module supplies:

```python
counting_function(energies, T)
```

and the leading smooth Riemann–von Mangoldt benchmark.

The purpose is to test whether a candidate spectrum has the correct large-scale density, not merely whether several low levels happen to be close to known zeros.

---

# 33. `validation.py`

This module performs post-construction spectral comparisons.

It reports:

- RMSE;
- relative RMSE;
- maximum absolute error;
- mean absolute error.

The module is logically downstream of operator construction.

The correct workflow is:

```math
\text{construct candidate}
\rightarrow
\text{freeze candidate}
\rightarrow
\text{compare with reference}.
```

---

# 34. Installation

Clone the repository and install it in editable mode:

```bash
git clone <repository-url>
cd rot-hp-infinite-operator
python -m pip install -e ".[dev]"
```

Run the tests:

```bash
pytest
```

---

# 35. Quick start from a root file

Suppose a validated arithmetic calculation has generated

```text
data/arithmetic_roots.csv
```

with a column called `energy`.

```python
from rot_hp_operator import (
    ArithmeticRootSequence,
    InfiniteDiagonalOperator,
)

roots = ArithmeticRootSequence.from_csv(
    "data/arithmetic_roots.csv",
    cutoff_label="X=8000",
    uses_zeta_zeros_in_construction=False,
)

H = InfiniteDiagonalOperator(roots.energies)

print("levels:", len(H))
print("strictly increasing:", H.is_strictly_increasing())
print(H.compact_resolvent_certificate())
```

The Python object contains a finite represented prefix.

The mathematical infinite operator is defined by the complete sequence supplied by the underlying arithmetic construction.

---

# 36. Creating a secular model

A new arithmetic model can be added without changing the operator framework.

```python
from rot_hp_operator.secular import CallableSecularModel

model = CallableSecularModel(
    func=my_arithmetic_secular_function,
    cutoff_label="X=8000",
    name="my-arithmetic-model-v1",
    uses_zeta_zeros_in_construction=False,
)
```

Then scan for real roots:

```python
from rot_hp_operator.roots import scan_bracketed_roots

roots = scan_bracketed_roots(
    model,
    e_min=0.0,
    e_max=500.0,
    step=0.01,
    xtol=1e-12,
    rtol=1e-12,
)
```

The root sequence can then be passed directly into `InfiniteDiagonalOperator`.

---

# 37. Building a finite Jacobi realization

```python
import numpy as np

from rot_hp_operator import jacobi_from_discrete_measure

weights = np.ones(len(roots.energies))

J = jacobi_from_discrete_measure(
    roots.energies,
    weights=weights,
    dimension=64,
)

print(J.diagonal)
print(J.off_diagonal)
print(J.matrix)
```

The Jacobi matrix is symmetric:

```math
J_N=J_N^T.
```

Its finite eigenvalues can be inspected with:

```python
print(J.eigenvalues())
```

---

# 38. Cayley transformation

```python
from rot_hp_operator import cayley_to_unit_circle

z = cayley_to_unit_circle(roots.energies)

print(abs(z))
```

For exact real input,

```math
|z_n|=1.
```

This is useful for unitary and CMV experiments.

---

# 39. Resolvent calculation

For a non-real spectral parameter, for example

```math
z=i,
```

the resolvent is explicit.

```python
v = [1.0, 0.5, 0.25]

out = H.resolvent_apply(1j, v)

print(out)
```

Mathematically,

```math
[(H_X-i)^{-1}v]_n
=
\frac{v_n}{E_{n,X}-i}.
```

---

# 40. Reproducibility manifest

A research run should record enough information to reconstruct the candidate independently.

Recommended metadata include:

```json
{
  "cutoff_label": "X=...",
  "secular_model": "...",
  "secular_model_version": "...",
  "root_scan_min": 0.0,
  "root_scan_max": 500.0,
  "root_scan_step": 0.01,
  "root_tolerance": 1e-12,
  "uses_zeta_zeros_in_construction": false,
  "arithmetic_source_sha256": "...",
  "number_of_roots": 100
}
```

The repository contains SHA-256 and manifest-writing helpers.

---

# 41. Recommended theorem structure for publication

A paper based on this codebase should separate assumptions from conclusions.

## Assumption A: arithmetic root generation

For each fixed `X`, the independently defined arithmetic secular law produces a sequence

```math
E_{1,X}<E_{2,X}<\cdots
```

of real roots.

## Assumption B: unboundedness

```math
E_{n,X}\to\infty.
```

## Theorem 1: self-adjointness

The maximal multiplication operator

```math
H_Xe_n=E_{n,X}e_n
```

is self-adjoint.

## Theorem 2: compact resolvent

Under Assumption B,

```math
(H_X-z)^{-1}
```

is compact for non-real `z`.

## Theorem 3: finite-depth convergence

The canonical coordinate truncations converge to `H_X` in strong-resolvent sense.

## Computational section

Only after those statements should the paper report numerical comparisons with the Riemann spectrum.

This prevents numerical spectral agreement from being confused with the proof of operator existence.

---

# 42. Stronger result still needed at fixed cutoff

For the fixed-cutoff construction to be genuinely compelling mathematically, the project should prove from the explicit arithmetic secular law that:

```math
F_X(E)
```

has infinitely many real roots,

```math
E_{1,X}<E_{2,X}<\cdots,
```

and

```math
E_{n,X}\to\infty.
```

If those properties are merely inferred from a finite numerical scan, then the infinite operator remains conditional on the continuation of the root sequence.

Accordingly, the code distinguishes an **operator theorem conditional on the complete sequence** from finite-prefix evidence.

---

# 43. Globalization problem

The main operator-level barrier is the removal of `X`.

A successful theorem might have the form:

> There exists a self-adjoint operator `H` such that for every `z\in\mathbb C\setminus\mathbb R`,

```math
(H_X-z)^{-1}
\longrightarrow
(H-z)^{-1}
```

strongly as `X\to\infty`.

An even stronger statement would be

```math
\left\|
(H_X-z)^{-1}
-
(H-z)^{-1}
\right\|
\to0.
```

The numerical program has explored smoothing/regularization because raw arithmetic cutoff dependence can oscillate.

Any final proof must show that the regularization is canonical and does not encode information from the target zero spectrum.

---

# 44. Exact Hilbert–Pólya endpoint

The desired endpoint is an independently defined self-adjoint operator `H` satisfying all of the following:

```math
H=H^\ast,
```

```math
(H-z)^{-1}\ \text{compact},
```

```math
\sigma(H)=\{\pm\gamma_n\},
```

and preferably an exact analytic identity tying its spectral determinant or Weyl function to `\Xi`.

At that point self-adjointness would force all spectral ordinates to be real.

But until exact spectral equality is proved, the current object should be called an **arithmetic Hilbert–Pólya candidate** or **infinite arithmetic spectral operator**, not the Hilbert–Pólya operator itself.

---

# 45. Current research roadmap

The highest-value remaining tasks are:

1. **Insert and freeze the exact validated arithmetic secular/scattering law.**
2. **Prove infinitely many real fixed-cutoff roots.**
3. **Prove `E_{n,X}\to\infty`.**
4. **Derive structured infinite Jacobi/CMV data directly from arithmetic input if possible.**
5. **Prove a canonical `X\to\infty` operator limit.**
6. **Complete the theta/secant positivity theorem if it supplies the required global positivity.**
7. **Establish an exact Weyl-function or regularized-determinant identity with `\Xi`.**
8. **Only then claim exact Hilbert–Pólya identification.**

The project should prioritize these theorem-level steps over reducing finite-zero RMSE by additional parameter fitting.

---

# 46. Research status matrix

| Component | Status |
|---|---|
| Fixed finite arithmetic spectral computations | Implemented experimentally |
| Real root-sequence interface | Implemented |
| Infinite maximal diagonal operator definition | Implemented |
| Self-adjointness theorem for real complete sequence | Established |
| Compact resolvent for `|E_n|\to\infty` | Established |
| Finite-depth strong-resolvent convergence | Established |
| Finite Jacobi realization | Implemented |
| Cayley/unitary spectral mapping | Implemented |
| Counting-function benchmark | Implemented |
| Post-construction RMSE comparison | Implemented |
| Exact project-specific arithmetic secular law in this generic package | To be inserted/frozen |
| Proof of infinitely many arithmetic roots | Open |
| Proof of fixed-cutoff root unboundedness from secular law | Open unless separately supplied |
| Canonical `X\to\infty` operator limit | Open |
| Exact Weyl function `= \Xi`-associated function | Open |
| Exact spectral determinant `= \Xi/\Xi(0)` | Open |
| Spectrum exactly equals Riemann-zero ordinates | Open |
| Riemann Hypothesis | Not proved |

---

# 47. Testing

Run:

```bash
pytest -q
```

The included tests cover:

- diagonal operator application;
- resolvent calculation;
- secular root scanning on a toy model;
- Jacobi symmetry;
- Cayley round-trip;
- spectral-comparison utilities.

The toy secular model and synthetic root file are software tests only and carry no number-theoretic claim.

---

# 48. Example data warning

`data/example_roots.csv` contains synthetic monotonically increasing values.

It exists solely so the package can be executed immediately.

It is **not** a Riemann-zero dataset and is **not** evidence for the operator hypothesis.

For a real research run, replace it with output from the frozen arithmetic secular implementation and preserve the construction manifest.

---

# 49. Citation

If this repository is used in research, cite the associated software and manuscript.

See:

```text
CITATION.cff
```

The repository should receive a version tag and permanent archive identifier before formal publication.

---

# 50. License

The code is released under the MIT License unless otherwise specified.

See:

```text
LICENSE
```

---

# 51. Final perspective

The principal achievement represented by this codebase is not a numerical fit to a list of zeros.

It is the separation of the Hilbert–Pólya problem into a sequence of mathematically testable stages:

```math
\boxed{
\text{arithmetic law}
\rightarrow
\text{real spectral sequence}
\rightarrow
\text{infinite self-adjoint }H_X
\rightarrow
\text{cutoff-independent }H
\rightarrow
\text{exact }\Xi\text{ identification}
}
```

At fixed arithmetic cutoff, the operator-theoretic step is clean once the complete real unbounded root sequence has been established.

The decisive unresolved work is therefore no longer merely “build a large matrix.”

It is to prove that the arithmetic construction possesses the required infinite real spectrum, remove the arithmetic cutoff canonically, and establish an exact analytic identity between the resulting self-adjoint spectral object and the Riemann `\Xi` function.

That is the standard by which this candidate should ultimately be judged.
