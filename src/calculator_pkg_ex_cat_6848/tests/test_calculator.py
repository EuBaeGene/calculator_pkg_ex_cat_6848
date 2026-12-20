from ..calculator import Calculator
import pytest

class TestCalculator:
    def  test_Add(self) -> None:
        assert Calculator().add(1, 2) == 3, "Add failed"
    
    def test_substract(self) -> None:
        assert Calculator().subtract(1, 2) == -1, "Substract failed"
    
    def test_multiply(self) -> None:
        assert Calculator().multiply(1, 2) == 2, "Multiply failed"
    
    def test_divide(self) -> None:
        assert Calculator().divide(1, 2) == 0.5, "Divide failed"
    
    def test_divide_zero(self) -> None:
        with pytest.raises(ZeroDivisionError):
            Calculator().divide(1, 0)