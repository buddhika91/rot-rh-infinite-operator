import numpy as np
from rot_hp_operator.jacobi import jacobi_from_discrete_measure


def test_jacobi_is_symmetric_and_real():
    e = np.array([1.0, 2.0, 4.0, 7.0])
    j = jacobi_from_discrete_measure(e)
    np.testing.assert_allclose(j.matrix, j.matrix.T, atol=1e-12)
    assert np.all(j.off_diagonal >= 0)
