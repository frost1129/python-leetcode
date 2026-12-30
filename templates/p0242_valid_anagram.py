"""242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/

t có phải là đảo chữ của s không?
Luyện: đếm bằng dict.get, rồi viết lại bằng Counter.
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ...


def test_valid_anagram():
    f = Solution().isAnagram
    assert f("anagram", "nagaram") == True
    assert f("rat", "car") == False
    assert f("aab", "abb") == False
    assert f("a", "ab") == False
