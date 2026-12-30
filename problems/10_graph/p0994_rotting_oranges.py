"""994. Rotting Oranges (Medium)
https://leetcode.com/problems/rotting-oranges/

0 là ô trống, 1 là cam tươi, 2 là cam thối. Mỗi phút cam thối lây sang cam tươi kề 4 hướng. Bao nhiêu phút thì hết cam tươi? Không thể thì -1.
"""


class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        ...


def test_oranges_rotting():
    f = Solution().orangesRotting
    assert f([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert f([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    assert f([[2, 1, 1, 1, 2]]) == 2  # both ends spread at once
    assert f([[0, 2]]) == 0
    assert f([[1]]) == -1
