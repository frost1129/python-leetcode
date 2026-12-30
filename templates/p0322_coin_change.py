"""322. Coin Change (Medium)
https://leetcode.com/problems/coin-change/

Số đồng xu ít nhất để đủ amount, mỗi loại dùng thoải mái. Không được thì -1.
"""


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        ...


def test_coin_change():
    f = Solution().coinChange
    assert f([1, 2, 5], 11) == 3
    assert f([1, 3, 4], 6) == 2
    assert f([2], 3) == -1
    assert f([1], 0) == 0
