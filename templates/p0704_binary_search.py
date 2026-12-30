"""704. Binary Search (Easy)
https://leetcode.com/problems/binary-search/

Tìm chỉ số của target trong mảng tăng dần, không có thì -1. Yêu cầu O(log n).
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        ...


def test_binary_search():
    f = Solution().search
    assert f([-1, 0, 3, 5, 9, 12], 9) == 4
    assert f([-1, 0, 3, 5, 9, 12], 2) == -1
    assert f([5], 5) == 0
