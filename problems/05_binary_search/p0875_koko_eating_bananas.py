"""875. Koko Eating Bananas (Medium)
https://leetcode.com/problems/koko-eating-bananas/

Mỗi giờ ăn tối đa k quả và chỉ từ một nải. Tìm k nhỏ nhất để ăn hết các nải trong h giờ.
"""


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        ...


def test_min_eating_speed():
    f = Solution().minEatingSpeed
    assert f([3, 6, 7, 11], 8) == 4
    assert f([30, 11, 23, 4, 20], 5) == 30
    assert f([30, 11, 23, 4, 20], 6) == 23
    assert f([1], 5) == 1
    assert f([312884470], 312884469) == 2
