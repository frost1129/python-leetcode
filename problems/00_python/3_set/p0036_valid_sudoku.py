"""36. Valid Sudoku (Medium)
https://leetcode.com/problems/valid-sudoku/

Các ô đã điền có hợp lệ không: không trùng số trong hàng, cột, ô 3x3? Ô trống là '.'.
Luyện: set chứa tuple; r // 3 và c // 3 cho biết ô 3x3.
"""


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        row = [set() for _ in range(9)]


def test_valid_sudoku():
    def f(*cells):
        board = [["."] * 9 for _ in range(9)]
        for r, c, digit in cells:
            board[r][c] = digit
        return Solution().isValidSudoku(board)

    assert f((0, 0, "5"), (4, 4, "5"), (0, 1, "3")) == True
    assert f((0, 0, "5"), (0, 8, "5")) == False  # cùng hàng
    assert f((0, 0, "5"), (8, 0, "5")) == False  # cùng cột
    assert f((0, 0, "5"), (2, 2, "5")) == False  # cùng ô 3x3
