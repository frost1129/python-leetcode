"""121. Best Time to Buy and Sell Stock (Easy)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Mua một ngày, bán một ngày sau đó. Trả về lãi lớn nhất, hoặc 0 nếu không thể lãi.
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        ...


def test_max_profit():
    f = Solution().maxProfit
    assert f([7, 1, 5, 3, 6, 4]) == 5
    assert f([7, 6, 4, 3, 1]) == 0
    assert f([1]) == 0
