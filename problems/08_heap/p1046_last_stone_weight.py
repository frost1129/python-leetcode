"""1046. Last Stone Weight (Easy)
https://leetcode.com/problems/last-stone-weight/

Mỗi lượt đập hai viên đá nặng nhất vào nhau: bằng nhau thì cả hai vỡ, khác nhau thì còn lại phần chênh lệch. Trả về cân nặng viên cuối cùng, hoặc 0.
"""


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        ...


def test_last_stone_weight():
    f = Solution().lastStoneWeight
    assert f([2, 7, 4, 1, 8, 1]) == 1
    assert f([3, 7, 2]) == 2
    assert f([2, 2]) == 0
    assert f([1]) == 1
