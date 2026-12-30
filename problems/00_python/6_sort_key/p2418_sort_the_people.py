"""2418. Sort the People (Easy)
https://leetcode.com/problems/sort-the-people/

Trả về tên theo chiều cao giảm dần. Các chiều cao khác nhau.
Luyện: zip rồi sort với key và reverse.
"""


class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        ...


def test_sort_people():
    f = Solution().sortPeople
    assert f(["Mary", "John", "Emma"], [180, 165, 170]) == ["Mary", "Emma", "John"]
    assert f(["Bob", "Alice", "Bob"], [155, 185, 150]) == ["Alice", "Bob", "Bob"]
