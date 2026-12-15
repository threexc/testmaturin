import testmaturin


def test_sum_as_string():
    assert testmaturin.sum_as_string(1, 2) == "3"
