from calculator_pkg_ex_cat_6848 import FileCalculator


def test_file_calculator() -> None:
    assert FileCalculator().add_file() == 6, "Add file failed"
