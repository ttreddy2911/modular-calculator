
import pytest
from app.calculation.factory import CalculationFactory


def test_factory_add():
    calc = CalculationFactory.create("add", 2, 2)
    assert calc.result == 4


def test_invalid_operation():
    with pytest.raises(ValueError):
        CalculationFactory.create("wrong", 1, 2)
