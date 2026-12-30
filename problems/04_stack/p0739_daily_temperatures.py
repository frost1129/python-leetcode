"""739. Daily Temperatures (Medium)
https://leetcode.com/problems/daily-temperatures/

Với mỗi ngày, phải chờ bao nhiêu ngày để ấm hơn? Không có thì 0.
"""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ...


def test_daily_temperatures():
    f = Solution().dailyTemperatures
    assert f([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert f([30, 30]) == [0, 0]
