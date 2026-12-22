import pytest

from calc import divide, multiplica, soma


def test_soma():
    assert soma(2, 3) == 5


def test_multiplica():
    assert multiplica(3, 4) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_divide_por_zero():
    with pytest.raises(ValueError):
        divide(1, 0)
