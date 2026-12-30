"""599. Minimum Index Sum of Two Lists (Easy)
https://leetcode.com/problems/minimum-index-sum-of-two-lists/

Tìm các chuỗi có ở cả hai list với tổng chỉ số nhỏ nhất. Thứ tự tùy ý.
Luyện: dựng dict {giá trị: chỉ số} bằng enumerate.
"""


class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        ...


def test_find_restaurant():
    f = lambda a, b: sorted(Solution().findRestaurant(a, b))
    assert f(["pho", "bun", "com"], ["com", "mi", "pho"]) == ["com", "pho"]
    assert f(["pho", "bun", "com"], ["com", "pho"]) == ["pho"]
    assert f(["a", "b"], ["b", "a"]) == ["a", "b"]
