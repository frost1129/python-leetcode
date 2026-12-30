"""695. Max Area of Island (Medium)
https://leetcode.com/problems/max-area-of-island/

Đảo gồm các ô 1 nối nhau theo 4 hướng. Trả về diện tích đảo lớn nhất, hoặc 0 nếu không có đảo.
"""


class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        ...


def test_max_area_of_island():
    f = lambda rows: Solution().maxAreaOfIsland([[int(cell) for cell in row] for row in rows])
    assert f(["110", "010", "001"]) == 3
    assert f(["101", "111"]) == 5
    assert f(["10", "01"]) == 1  # diagonals do not connect
    assert f(["00"]) == 0
