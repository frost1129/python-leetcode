"""206. Reverse Linked List (Easy)
https://leetcode.com/problems/reverse-linked-list/

Đảo ngược danh sách liên kết và trả về head mới.
"""

from lc import ListNode, linked, to_list


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        ...


def test_reverse_list():
    f = lambda values: to_list(Solution().reverseList(linked(values)))
    assert f([1, 2, 3, 4, 5]) == [5, 4, 3, 2, 1]
    assert f([]) == []
