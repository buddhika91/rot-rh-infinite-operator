import numpy as np
from rot_hp_operator.operator import InfiniteDiagonalOperator


def test_operator_basic():
    H = InfiniteDiagonalOperator([1.0, 2.0, 4.0, 8.0])
    assert H.is_strictly_increasing()
    assert H.is_positive()
    v = np.array([1.0, 2.0])
    np.testing.assert_allclose(H.apply_prefix(v), [1.0, 4.0])


def test_resolvent():
    H = InfiniteDiagonalOperator([1.0, 2.0, 4.0])
    v = np.array([1.0, 1.0, 1.0])
    out = H.resolvent_apply(1j, v)
    np.testing.assert_allclose(out, v / (np.array([1.0, 2.0, 4.0]) - 1j))
