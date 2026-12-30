"""19. Remove Nth Node From End of List (Medium)
https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Xóa node thứ n tính từ cuối và trả về head. Thử làm trong một lượt duyệt.
"""

from lc import ListNode, linked, to_list


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        ...


def test_remove_nth():
    f = lambda values, n: to_list(Solution().removeNthFromEnd(linked(values), n))
    assert f([1, 2, 3, 4, 5], 2) == [1, 2, 3, 5]
    assert f([1, 2], 2) == [2]
    assert f([1], 1) == []
