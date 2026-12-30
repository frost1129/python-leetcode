"""1636. Sort Array by Increasing Frequency (Easy)
https://leetcode.com/problems/sort-array-by-increasing-frequency/

Sort theo tần suất tăng dần; cùng tần suất thì giá trị giảm dần.
Luyện: key trả về tuple, đổi dấu để đảo chiều một tiêu chí.
"""


class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        ...


def test_frequency_sort():
    f = Solution().frequencySort
    assert f([1, 1, 2, 2, 2, 3]) == [3, 1, 1, 2, 2, 2]
    assert f([2, 3, 1, 3, 2]) == [1, 3, 3, 2, 2]
