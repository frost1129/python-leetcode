"""189. Rotate Array (Medium)
https://leetcode.com/problems/rotate-array/

Xoay nums sang phải k bước. Sửa trực tiếp nums, không return.
Luyện: phân biệt nums = ... và nums[:] = ...; k có thể lớn hơn len(nums).
"""


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        l = len(nums)
        deg = l - (k % l)
        nums[:] = nums[deg:] + nums[:deg]

def test_rotate():
    def f(nums, k):
        Solution().rotate(nums, k)
        return nums

    assert f([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
    assert f([1, 2], 3) == [2, 1]
    assert f([1, 2], 0) == [1, 2]
