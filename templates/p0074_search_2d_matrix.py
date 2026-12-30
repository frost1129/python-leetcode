"""74. Search a 2D Matrix (Medium)
https://leetcode.com/problems/search-a-2d-matrix/

Mỗi hàng tăng dần, số đầu hàng lớn hơn số cuối hàng trước. target có trong ma trận không? Yêu cầu O(log(m*n)).
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        ...


def test_search_matrix():
    f = Solution().searchMatrix
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert f(matrix, 3) == True
    assert f(matrix, 13) == False
    assert f(matrix, 60) == True
    assert f(matrix, 0) == False
    assert f([[1]], 1) == True
