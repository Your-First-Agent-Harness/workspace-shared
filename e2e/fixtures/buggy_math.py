"""e2e 夹具:含 bug 的模块(复制到临时仓库时改名为 math_utils.py)。"""


def median(numbers: list[float]) -> float:
    """返回中位数。当前实现有 bug:偶数长度时未取中间两数的平均值。"""
    if not numbers:
        raise ValueError("median requires at least one number")
    ordered = numbers.sort()  # bug:list.sort() 原地排序且返回 None
    mid = len(numbers) // 2
    return ordered[mid]
