"""70. Climbing Stairs (Easy)
https://leetcode.com/problems/climbing-stairs/

Mỗi lần bước 1 hoặc 2 bậc. Có bao nhiêu cách lên n bậc?
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        ...


def test_climb_stairs():
    f = Solution().climbStairs
    assert f(1) == 1
    assert f(3) == 3
    assert f(45) == 1836311903
