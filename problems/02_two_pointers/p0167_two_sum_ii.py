"""167. Two Sum II - Input Array Is Sorted (Medium)
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Mảng đã sort tăng dần, luôn có đúng một cặp có tổng bằng target. Trả về hai vị trí, đếm từ 1. Yêu cầu bộ nhớ O(1).
"""


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        ...


def test_two_sum_sorted():
    f = Solution().twoSum
    assert f([2, 7, 11, 15], 9) == [1, 2]
    assert f([2, 3, 4], 6) == [1, 3]
    assert f([-1, 0], -1) == [1, 2]
    assert f([1, 3, 3, 8], 6) == [2, 3]
