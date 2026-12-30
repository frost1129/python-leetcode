"""153. Find Minimum in Rotated Sorted Array (Medium)
https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Mảng tăng dần (không trùng) đã bị xoay. Tìm giá trị nhỏ nhất. Yêu cầu O(log n).
"""


class Solution:
    def findMin(self, nums: list[int]) -> int:
        ...


def test_find_min():
    f = Solution().findMin
    assert f([3, 4, 5, 1, 2]) == 1
    assert f([11, 13, 15, 17]) == 11
    assert f([2, 1]) == 1
    assert f([1]) == 1
