"""867. Transpose Matrix (Easy)
https://leetcode.com/problems/transpose-matrix/

Đổi hàng thành cột.
Luyện: zip(*matrix), chú ý zip trả về tuple chứ không phải list.
"""


class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        ...


def test_transpose():
    f = Solution().transpose
    assert f([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert f([[7]]) == [[7]]
