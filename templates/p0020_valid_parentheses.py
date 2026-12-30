"""20. Valid Parentheses (Easy)
https://leetcode.com/problems/valid-parentheses/

Chuỗi chỉ gồm ()[]{}. Các ngoặc có đóng đúng loại và đúng thứ tự không?
"""


class Solution:
    def isValid(self, s: str) -> bool:
        ...


def test_valid_parentheses():
    f = Solution().isValid
    assert f("()[]{}") == True
    assert f("([)]") == False
    assert f("(") == False
    assert f("]") == False
