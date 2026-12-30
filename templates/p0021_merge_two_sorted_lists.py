"""21. Merge Two Sorted Lists (Easy)
https://leetcode.com/problems/merge-two-sorted-lists/

Trộn hai danh sách liên kết đã sort thành một danh sách đã sort và trả về head.
"""

from lc import ListNode, linked, to_list


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        ...


def test_merge_two_lists():
    f = lambda a, b: to_list(Solution().mergeTwoLists(linked(a), linked(b)))
    assert f([1, 2, 4], [1, 3, 4]) == [1, 1, 2, 3, 4, 4]
    assert f([5], [1, 2, 4]) == [1, 2, 4, 5]
    assert f([], [0]) == [0]
    assert f([], []) == []
