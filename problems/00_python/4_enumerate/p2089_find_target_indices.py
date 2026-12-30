"""2089. Find Target Indices After Sorting Array (Easy)
https://leetcode.com/problems/find-target-indices-after-sorting-array/

Sort nums tăng dần rồi trả về mọi chỉ số có giá trị target.
Luyện: enumerate(sorted(...)).
"""


class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        ...


def test_target_indices():
    f = Solution().targetIndices
    assert f([1, 2, 5, 2, 3], 2) == [1, 2]
    assert f([1, 2, 5, 2, 3], 5) == [4]
    assert f([1, 2, 5, 2, 3], 4) == []
