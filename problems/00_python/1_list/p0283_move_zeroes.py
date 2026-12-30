"""283. Move Zeroes (Easy)
https://leetcode.com/problems/move-zeroes/

Dồn mọi số 0 về cuối, giữ thứ tự các số khác. Sửa trực tiếp nums, không return.
Luyện: sửa list tại chỗ, tránh xóa phần tử khi đang duyệt.
"""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        pos = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                continue
            nums[i], nums[pos] = nums[pos], nums[i]
            pos += 1


def test_move_zeroes():
    def f(nums):
        Solution().moveZeroes(nums)
        return nums

    assert f([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
    assert f([0, 0, 1]) == [1, 0, 0]
    assert f([0]) == [0]
