"""78. Subsets (Medium)
https://leetcode.com/problems/subsets/

Trả về mọi tập con của mảng không trùng. Thứ tự tùy ý.
"""


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ...


def test_subsets():
    f = lambda nums: sorted(sorted(subset) for subset in Solution().subsets(nums))
    assert f([1, 2, 3]) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
    assert f([0]) == [[], [0]]
