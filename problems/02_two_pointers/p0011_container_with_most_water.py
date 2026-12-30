"""11. Container With Most Water (Medium)
https://leetcode.com/problems/container-with-most-water/

height[i] là chiều cao vách đứng tại i. Chọn hai vách để chứa được nhiều nước nhất, trả về lượng nước đó.
"""


class Solution:
    def maxArea(self, height: list[int]) -> int:
        ...


def test_max_area():
    f = Solution().maxArea
    assert f([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert f([1, 1]) == 1
    assert f([0, 5]) == 0
    assert f([4, 3, 2, 1, 4]) == 16
