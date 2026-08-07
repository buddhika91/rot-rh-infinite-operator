import math
import numpy as np
from rot_hp_operator.secular import CallableSecularModel
from rot_hp_operator.roots import scan_bracketed_roots


def test_scan_sine_roots():
    model = CallableSecularModel(math.sin, "toy", name="sine")
    roots = scan_bracketed_roots(model, 0.1, 10.0, 0.05)
    np.testing.assert_allclose(roots.energies[:3], [math.pi, 2*math.pi, 3*math.pi], atol=1e-10)
