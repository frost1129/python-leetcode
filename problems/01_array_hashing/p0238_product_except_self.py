"""238. Product of Array Except Self (Medium)
https://leetcode.com/problems/product-of-array-except-self/

Với mỗi vị trí, trả về tích của tất cả phần tử còn lại. Yêu cầu O(n), không dùng phép chia.
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        ...


def test_product_except_self():
    f = Solution().productExceptSelf
    assert f([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert f([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert f([0, 4, 0]) == [0, 0, 0]
    assert f([5, 2]) == [2, 5]
