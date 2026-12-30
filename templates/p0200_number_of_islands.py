"""200. Number of Islands (Medium)
https://leetcode.com/problems/number-of-islands/

Đếm số đảo: các ô '1' nối nhau theo 4 hướng.
"""


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        ...


def test_num_islands():
    f = lambda rows: Solution().numIslands([list(row) for row in rows])
    assert f(["11110", "11010", "11000", "00000"]) == 1
    assert f(["11000", "11000", "00100", "00011"]) == 3
    assert f(["0"]) == 0
