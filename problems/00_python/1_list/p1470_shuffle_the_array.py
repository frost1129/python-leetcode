"""1470. Shuffle the Array (Easy)
https://leetcode.com/problems/shuffle-the-array/

nums = [x1..xn, y1..yn]. Trả về [x1, y1, x2, y2, ...].
Luyện: cắt list bằng slicing, gán vào slice có bước nhảy.
"""


class Solution:
    def shuffle(self, nums: list[int], n: int) -> list[int]:
        result = []
        for i in range(n):
            result.append(nums[i])
            result.append(nums[n+i])
        return result


def test_shuffle():
    f = Solution().shuffle
    assert f([2, 5, 1, 3, 4, 7], 3) == [2, 3, 5, 4, 1, 7]
    assert f([1, 2], 1) == [1, 2]
