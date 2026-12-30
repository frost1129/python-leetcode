"""56. Merge Intervals (Medium)
https://leetcode.com/problems/merge-intervals/

Gộp các khoảng [start, end] chồng hoặc chạm nhau.
Luyện: sort theo start rồi so với khoảng cuối trong kết quả.
"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        ...


def test_merge_intervals():
    f = lambda intervals: sorted(Solution().merge(intervals))
    assert f([[8, 10], [1, 3], [2, 6], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert f([[1, 4], [4, 5]]) == [[1, 5]]
    assert f([[1, 4], [2, 3]]) == [[1, 4]]
