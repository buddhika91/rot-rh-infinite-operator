import numpy as np
from rot_hp_operator.cayley import cayley_to_unit_circle, inverse_cayley


def test_cayley_roundtrip():
    e = np.array([1.0, 2.0, 10.0])
    z = cayley_to_unit_circle(e)
    np.testing.assert_allclose(np.abs(z), 1.0, atol=1e-12)
    back = inverse_cayley(z)
    np.testing.assert_allclose(back.real, e, atol=1e-12)
    np.testing.assert_allclose(back.imag, 0.0, atol=1e-12)
