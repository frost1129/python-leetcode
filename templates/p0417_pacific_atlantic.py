"""417. Pacific Atlantic Water Flow (Medium)
https://leetcode.com/problems/pacific-atlantic-water-flow/

Nước chảy sang ô kề có độ cao thấp hơn hoặc bằng. Biển Pacific giáp cạnh trên và trái, Atlantic giáp cạnh dưới và phải. Tìm các ô [r, c] chảy được ra cả hai. Thứ tự tùy ý.
"""


class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        ...


def test_pacific_atlantic():
    f = lambda heights: sorted(list(cell) for cell in Solution().pacificAtlantic(heights))
    grid = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    assert f(grid) == [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    assert f([[1]]) == [[0, 0]]
    assert f([[1, 1], [1, 1]]) == [[0, 0], [0, 1], [1, 0], [1, 1]]
    # the center is a pit, every other cell drains both ways
    assert f([[3, 3, 3], [3, 1, 3], [0, 2, 4]]) == [[r, c] for r in range(3) for c in range(3) if (r, c) != (1, 1)]
