"""1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/

Trả về chỉ số của hai phần tử có tổng bằng target. Luôn có đúng một đáp án.
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ...


def test_two_sum():
    f = lambda *args: sorted(Solution().twoSum(*args))
    assert f([2, 7, 11, 15], 9) == [0, 1]
    assert f([3, 2, 4], 6) == [1, 2]
    assert f([3, 3], 6) == [0, 1]
