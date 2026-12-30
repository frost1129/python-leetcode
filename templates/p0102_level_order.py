"""102. Binary Tree Level Order Traversal (Medium)
https://leetcode.com/problems/binary-tree-level-order-traversal/

Trả về giá trị các node theo từng tầng, trái sang phải.
"""

from lc import TreeNode, tree


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ...


def test_level_order():
    f = lambda values: Solution().levelOrder(tree(values))
    assert f([3, 9, 20, None, None, 15, 7]) == [[3], [9, 20], [15, 7]]
    assert f([]) == []
