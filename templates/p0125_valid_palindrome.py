"""125. Valid Palindrome (Easy)
https://leetcode.com/problems/valid-palindrome/

Chuỗi có đối xứng không, nếu chỉ xét chữ và số, không phân biệt hoa thường?
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        ...


def test_valid_palindrome():
    f = Solution().isPalindrome
    assert f("A man, a plan, a canal: Panama") == True
    assert f("race a car") == False
    assert f(" ") == True
    assert f("0P") == False
