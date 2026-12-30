"""219. Contains Duplicate II (Easy)
https://leetcode.com/problems/contains-duplicate-ii/

Có hai chỉ số i != j sao cho nums[i] == nums[j] và |i - j| <= k không?
Luyện: enumerate kèm dict lưu vị trí gặp gần nhất.
"""


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        ...


def test_nearby_duplicate():
    f = Solution().containsNearbyDuplicate
    assert f([1, 2, 3, 1], 3) == True
    assert f([1, 0, 1, 1], 1) == True
    assert f([1, 2, 3, 1, 2, 3], 2) == False
