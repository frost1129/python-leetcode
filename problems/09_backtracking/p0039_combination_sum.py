"""39. Combination Sum (Medium)
https://leetcode.com/problems/combination-sum/

Mọi tổ hợp có tổng bằng target, mỗi số được dùng nhiều lần. Thứ tự tùy ý.
"""


class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ...


def test_combination_sum():
    f = lambda nums, target: sorted(sorted(combo) for combo in Solution().combinationSum(nums, target))
    assert f([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert f([2, 3, 5], 8) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert f([2], 1) == []
