"""3. Longest Substring Without Repeating Characters (Medium)
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Độ dài chuỗi con liên tiếp dài nhất không có ký tự lặp.
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ...


def test_longest_substring():
    f = Solution().lengthOfLongestSubstring
    assert f("abcabcbb") == 3
    assert f("bbbbb") == 1
    assert f("abba") == 2
    assert f("") == 0
