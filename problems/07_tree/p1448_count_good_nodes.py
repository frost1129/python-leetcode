"""1448. Count Good Nodes in Binary Tree (Medium)
https://leetcode.com/problems/count-good-nodes-in-binary-tree/

Node là tốt nếu trên đường từ gốc tới nó không có giá trị nào lớn hơn nó. Đếm số node tốt.
"""

from lc import TreeNode, tree


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ...


def test_good_nodes():
    f = lambda values: Solution().goodNodes(tree(values))
    assert f([3, 1, 4, 3, None, 1, 5]) == 4
    assert f([2, 2, 2]) == 3
    assert f([-1, -2, -3]) == 1
    assert f([1]) == 1
