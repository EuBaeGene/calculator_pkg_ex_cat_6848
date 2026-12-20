from ..calculator import Calculator
import pytest

class TestCalculator:
    def  test_Add(self):
        assert Calculator().add(1, 2) == 3, "Add failed"
    
    def test_substract(self):
        assert Calculator().subtract(1, 2) == -1, "Substract failed"
    
    def test_multiply(self):
        assert Calculator().multiply(1, 2) == 2, "Multiply failed"
    
    def test_divide(self):
        assert Calculator().divide(1, 2) == 0.5, "Divide failed"
    
    def test_divide_zero(self):
        with pytest.raises(ZeroDivisionError):
            Calculator().divide(1, 0)