"""155. Min Stack (Medium)
https://leetcode.com/problems/min-stack/

Thiết kế stack có thêm getMin trả về phần tử nhỏ nhất hiện có. Mọi thao tác phải O(1).
"""


class MinStack:
    def __init__(self):
        ...

    def push(self, val: int) -> None:
        ...

    def pop(self) -> None:
        ...

    def top(self) -> int:
        ...

    def getMin(self) -> int:
        ...


def build(*values):
    stack = MinStack()
    for value in values:
        stack.push(value)
    return stack


def test_min_returns_after_pop():
    stack = build(-2, 0, -3)
    assert stack.getMin() == -3
    stack.pop()
    assert stack.top() == 0
    assert stack.getMin() == -2


def test_duplicate_min():
    stack = build(1, 1)
    stack.pop()
    assert stack.getMin() == 1


def test_single_value():
    stack = build(5)
    assert (stack.top(), stack.getMin()) == (5, 5)


def test_push_after_empty():
    stack = build(1)
    stack.pop()
    stack.push(7)
    assert (stack.top(), stack.getMin()) == (7, 7)
