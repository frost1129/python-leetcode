"""179. Largest Number (Medium)
https://leetcode.com/problems/largest-number/

Ghép các số thành số lớn nhất có thể, trả về dạng chuỗi.
Luyện: khi key đơn giản không đủ: functools.cmp_to_key.
"""


class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        ...


def test_largest_number():
    f = Solution().largestNumber
    assert f([10, 2]) == "210"
    assert f([3, 30, 34, 5, 9]) == "9534330"
    assert f([0, 0]) == "0"
