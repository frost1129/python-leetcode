"""349. Intersection of Two Arrays (Easy)
https://leetcode.com/problems/intersection-of-two-arrays/

Các giá trị có mặt ở cả hai mảng, không lặp. Thứ tự tùy ý.
Luyện: phép giao &.
"""


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1) & set(nums2))
        
        base = set()
        for n in nums1:
            base.add(n)

        res = set()
        for n in nums2:
            if n in base: 
                res.add(n)
        return list(res)


def test_intersection():
    f = lambda a, b: sorted(Solution().intersection(a, b))
    assert f([1, 2, 2, 1], [2, 2]) == [2]
    assert f([4, 9, 5], [9, 4, 9, 8, 4]) == [4, 9]
    assert f([1], [2]) == []
