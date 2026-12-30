"""128. Longest Consecutive Sequence (Medium)
https://leetcode.com/problems/longest-consecutive-sequence/

Độ dài dãy số nguyên liên tiếp dài nhất, vị trí trong mảng không quan trọng. Yêu cầu O(n).
Luyện: tra set O(1), chỉ đếm từ số bắt đầu dãy.
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        ...


def test_longest_consecutive():
    f = Solution().longestConsecutive
    assert f([100, 4, 200, 1, 3, 2]) == 4
    assert f([1, 2, 0, 1]) == 3
    assert f([]) == 0
