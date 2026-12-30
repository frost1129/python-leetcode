"""217. Contains Duplicate (Easy)
https://leetcode.com/problems/contains-duplicate/

Có giá trị nào xuất hiện ít nhất hai lần không?
Luyện: so độ dài list và set, rồi thử cách dừng sớm bằng seen.
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        ...


def test_contains_duplicate():
    f = Solution().containsDuplicate
    assert f([1, 2, 3, 1]) == True
    assert f([1, 2, 3, 4]) == False
