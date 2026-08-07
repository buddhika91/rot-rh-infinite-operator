import numpy as np
from rot_hp_operator import ArithmeticRootSequence, jacobi_from_discrete_measure

roots = ArithmeticRootSequence.from_csv(
    "data/example_roots.csv",
    cutoff_label="synthetic-demo",
)

jr = jacobi_from_discrete_measure(
    roots.energies,
    weights=np.ones(len(roots.energies)),
    dimension=6,
)

print("Jacobi matrix:")
print(jr.matrix)
print("Jacobi eigenvalues:")
print(jr.eigenvalues())
