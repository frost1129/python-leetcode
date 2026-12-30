"""703. Kth Largest Element in a Stream (Easy)
https://leetcode.com/problems/kth-largest-element-in-a-stream/

Nhận k và các số ban đầu. Mỗi lần add một số, trả về số lớn thứ k hiện tại (tính cả trùng).
"""


class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        ...

    def add(self, val: int) -> int:
        ...


def test_kth_largest_stream():
    def f(k, nums, added):
        stream = KthLargest(k, nums)
        return [stream.add(value) for value in added]

    assert f(3, [4, 5, 8, 2], [3, 5, 10, 9, 4]) == [4, 5, 5, 8, 8]
    assert f(1, [], [-3, -2, -4]) == [-3, -2, -2]
    assert f(2, [0], [-1, 1]) == [-1, 0]
    assert f(2, [5, 5], [5]) == [5]
