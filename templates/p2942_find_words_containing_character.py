"""2942. Find Words Containing Character (Easy)
https://leetcode.com/problems/find-words-containing-character/

Chỉ số của các từ có chứa ký tự x. Thứ tự tùy ý.
Luyện: enumerate trong list comprehension có điều kiện.
"""


class Solution:
    def findWordsContaining(self, words: list[str], x: str) -> list[int]:
        ...


def test_find_words():
    f = lambda words, x: sorted(Solution().findWordsContaining(words, x))
    assert f(["leet", "code"], "e") == [0, 1]
    assert f(["abc", "bcd", "aaaa", "cbc"], "a") == [0, 2]
    assert f(["abc"], "z") == []
