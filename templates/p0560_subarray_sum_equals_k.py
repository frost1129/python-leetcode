"""560. Subarray Sum Equals K (Medium)
https://leetcode.com/problems/subarray-sum-equals-k/

Đếm số đoạn con liên tiếp có tổng bằng k. nums có thể có số âm.
Luyện: dict lưu số lần gặp mỗi tổng tiền tố.
"""


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        ...


def test_subarray_sum():
    f = Solution().subarraySum
    assert f([1, 1, 1], 2) == 2
    assert f([1, 2, 3], 3) == 2
    assert f([1, -1, 0], 0) == 3
    assert f([1], 0) == 0
