"""1768. Merge Strings Alternately (Easy)
https://leetcode.com/problems/merge-strings-alternately/

Ghép xen kẽ từng ký tự, bắt đầu từ word1. Phần dư nối vào cuối.
Luyện: zip dừng ở chuỗi ngắn hơn; thử itertools.zip_longest.
"""


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ...


def test_merge_alternately():
    f = Solution().mergeAlternately
    assert f("abc", "pqr") == "apbqcr"
    assert f("ab", "pqrs") == "apbqrs"
    assert f("abcd", "pq") == "apbqcd"
