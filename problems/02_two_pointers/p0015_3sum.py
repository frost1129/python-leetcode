"""15. 3Sum (Medium)
https://leetcode.com/problems/3sum/

Tìm mọi bộ ba khác nhau có tổng bằng 0. Thứ tự tùy ý.
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ...


def test_3sum():
    f = lambda nums: sorted(sorted(triplet) for triplet in Solution().threeSum(nums))
    assert f([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert f([0, 1, 1]) == []
    assert f([0, 0, 0, 0]) == [[0, 0, 0]]
