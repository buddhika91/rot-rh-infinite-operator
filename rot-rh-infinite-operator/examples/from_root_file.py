from rot_hp_operator import ArithmeticRootSequence, InfiniteDiagonalOperator

roots = ArithmeticRootSequence.from_csv(
    "data/example_roots.csv",
    cutoff_label="synthetic-demo",
    uses_zeta_zeros_in_construction=False,
)

H = InfiniteDiagonalOperator(roots.energies)

print("stored levels:", len(H))
print("strictly increasing:", H.is_strictly_increasing())
print("certificate:", H.compact_resolvent_certificate())
print("first 5x5 truncation:")
print(H.truncation(5))
