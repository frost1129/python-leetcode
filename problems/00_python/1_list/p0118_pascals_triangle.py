"""118. Pascal's Triangle (Easy)
https://leetcode.com/problems/pascals-triangle/

Trả về numRows hàng đầu của tam giác Pascal.
Luyện: list lồng nhau, dựng hàng mới từ hàng trước.
"""


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result = [[1] * (i+1) for i in range(numRows)]
        for i in range(2, numRows):
            for j in range(1, len(result[i - 1])):
                result[i][j] = result[i-1][j] + result[i-1][j-1]
        return result


def test_pascal():
    f = Solution().generate
    assert f(1) == [[1]]
    assert f(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
