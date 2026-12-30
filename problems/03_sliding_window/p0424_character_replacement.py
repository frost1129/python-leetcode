"""424. Longest Repeating Character Replacement (Medium)
https://leetcode.com/problems/longest-repeating-character-replacement/

Được đổi tối đa k ký tự của s (toàn chữ hoa). Đoạn liên tiếp gồm một chữ giống nhau dài nhất là bao nhiêu?
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ...


def test_character_replacement():
    f = Solution().characterReplacement
    assert f("ABAB", 2) == 4
    assert f("AABABBA", 1) == 4
    assert f("ABCDE", 0) == 1
    assert f("AAAA", 2) == 4
    assert f("ABBB", 1) == 4
