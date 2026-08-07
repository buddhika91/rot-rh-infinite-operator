from rot_hp_operator.validation import compare_spectra


def test_comparison_zero_error():
    c = compare_spectra([1,2,3], [1,2,3])
    assert c.rmse == 0.0
    assert c.relative_rmse_percent == 0.0
