"""118. Pascal's Triangle (Easy)
https://leetcode.com/problems/pascals-triangle/

Trả về numRows hàng đầu của tam giác Pascal.
Luyện: list lồng nhau, dựng hàng mới từ hàng trước.
"""


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ...


def test_pascal():
    f = Solution().generate
    assert f(1) == [[1]]
    assert f(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
