"""33. Search in Rotated Sorted Array (Medium)
https://leetcode.com/problems/search-in-rotated-sorted-array/

Mảng tăng dần (không trùng) đã bị xoay. Tìm chỉ số của target, không có thì -1. Yêu cầu O(log n).
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        ...


def test_search_rotated():
    f = Solution().search
    assert f([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert f([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert f([3, 1], 1) == 1
    assert f([1], 0) == -1
