"""215. Kth Largest Element in an Array (Medium)
https://leetcode.com/problems/kth-largest-element-in-an-array/

Phần tử lớn thứ k (tính cả trùng). Thử làm mà không sort cả mảng.
"""


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        ...


def test_kth_largest():
    f = Solution().findKthLargest
    assert f([3, 2, 1, 5, 6, 4], 2) == 5
    assert f([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
