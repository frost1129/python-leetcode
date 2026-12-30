"""133. Clone Graph (Medium)
https://leetcode.com/problems/clone-graph/

Nhận một node của đồ thị vô hướng liên thông. Trả về bản sao sâu: cùng cấu trúc nhưng không dùng lại node cũ.
"""


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []


class Solution:
    def cloneGraph(self, node: Node | None) -> Node | None:
        ...


def test_clone_graph():
    def check(adjacency):  # adjacency[i] lists the neighbors of node i + 1
        originals = [Node(i + 1) for i in range(len(adjacency))]
        for node, neighbors in zip(originals, adjacency):
            node.neighbors = [originals[value - 1] for value in neighbors]
        clone = Solution().cloneGraph(originals[0])
        assert clone is not None
        seen, pending = {clone.val: clone}, [clone]
        while pending:
            node = pending.pop()
            assert node not in originals, "node was not copied"
            assert [n.val for n in node.neighbors] == adjacency[node.val - 1]
            for neighbor in node.neighbors:
                if neighbor.val not in seen:
                    seen[neighbor.val] = neighbor
                    pending.append(neighbor)
                assert seen[neighbor.val] is neighbor, "node was copied twice"
        assert len(seen) == len(adjacency)

    check([[2, 4], [1, 3], [2, 4], [1, 3]])
    check([[2], [1]])
    check([[]])
    assert Solution().cloneGraph(None) is None
