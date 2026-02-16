
import pytest
from app.operation.operations import Operations


@pytest.mark.parametrize("a,b,result", [
    (2, 3, 5),
    (-1, 1, 0),
])
def test_add(a, b, result):
    assert Operations.add(a, b) == result


def test_divide_by_zero():
    with pytest.raises(ValueError):
        Operations.divide(5, 0)
