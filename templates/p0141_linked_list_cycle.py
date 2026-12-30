"""141. Linked List Cycle (Easy)
https://leetcode.com/problems/linked-list-cycle/

Danh sách liên kết có vòng lặp không? Thử làm với bộ nhớ O(1).
"""

from lc import ListNode, linked


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        ...


def test_has_cycle():
    def f(values, pos):  # the tail links back to index pos, -1 means no cycle
        head = linked(values)
        nodes, node = [], head
        while node:
            nodes.append(node)
            node = node.next
        if pos >= 0:
            nodes[-1].next = nodes[pos]
        return Solution().hasCycle(head)

    assert f([3, 2, 0, -4], 1) == True
    assert f([1], 0) == True
    assert f([1, 1, 1], -1) == False  # equal values are not a cycle
    assert f([], -1) == False
