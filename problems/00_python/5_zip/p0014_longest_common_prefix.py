"""14. Longest Common Prefix (Easy)
https://leetcode.com/problems/longest-common-prefix/

Tiền tố chung dài nhất của mọi chuỗi.
Luyện: zip(*strs) kết hợp set.
"""


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        ...


def test_common_prefix():
    f = Solution().longestCommonPrefix
    assert f(["flower", "flow", "flight"]) == "fl"
    assert f(["dog", "racecar", "car"]) == ""
    assert f(["ab", "a"]) == "a"
    assert f(["cir", "car"]) == "c"
