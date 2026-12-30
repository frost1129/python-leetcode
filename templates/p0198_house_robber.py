"""198. House Robber (Medium)
https://leetcode.com/problems/house-robber/

Không được lấy tiền ở hai nhà liền nhau. Trả về tổng tiền lớn nhất lấy được.
"""


class Solution:
    def rob(self, nums: list[int]) -> int:
        ...


def test_rob():
    f = Solution().rob
    assert f([2, 7, 9, 3, 1]) == 12
    assert f([2, 1, 1, 2]) == 4  # skipping two houses in a row can be best
    assert f([5]) == 5
    assert f([0, 0]) == 0
