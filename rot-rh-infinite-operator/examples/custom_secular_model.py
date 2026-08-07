"""
Template showing where the validated arithmetic secular law belongs.

Do not replace this with a fit to known zeta zeros if the intended claim is
a zero-free arithmetic operator construction.
"""

import math
from rot_hp_operator.secular import CallableSecularModel
from rot_hp_operator.roots import scan_bracketed_roots

# Toy secular function only, chosen so this example runs.
# THIS IS NOT THE ROT-RH ARITHMETIC SECULAR LAW.
toy = CallableSecularModel(
    func=lambda E: math.sin(E),
    cutoff_label="toy",
    name="toy-sine",
    uses_zeta_zeros_in_construction=False,
)

roots = scan_bracketed_roots(toy, 0.1, 30.0, 0.05)
print(roots.energies[:8])
