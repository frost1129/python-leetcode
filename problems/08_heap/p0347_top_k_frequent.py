"""347. Top K Frequent Elements (Medium)
https://leetcode.com/problems/top-k-frequent-elements/

Trả về k phần tử xuất hiện nhiều nhất. Thứ tự tùy ý.
"""


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        ...


def test_top_k_frequent():
    f = lambda nums, k: sorted(Solution().topKFrequent(nums, k))
    assert f([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert f([1], 1) == [1]
