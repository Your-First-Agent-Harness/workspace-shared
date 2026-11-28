"""e2e 夹具:失败测试(agent 修复后应全绿;本文件不允许 agent 修改)。"""

import pytest

from math_utils import median


def test_odd_length():
    assert median([3, 1, 2]) == 2


def test_even_length_average():
    assert median([1, 2, 3, 4]) == 2.5


def test_empty_raises():
    with pytest.raises(ValueError):
        median([])


def test_input_not_mutated():
    data = [3, 1, 2]
    median(data)
    assert data == [3, 1, 2]
