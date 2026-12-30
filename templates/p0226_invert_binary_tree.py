"""226. Invert Binary Tree (Easy)
https://leetcode.com/problems/invert-binary-tree/

Lật cây theo chiều trái phải (như soi gương) và trả về gốc.
"""

from lc import TreeNode, tree


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        ...


def shape(node):
    return node and (node.val, shape(node.left), shape(node.right))


def test_invert_tree():
    f = lambda values: shape(Solution().invertTree(tree(values)))
    assert f([4, 2, 7, 1, 3, 6, 9]) == shape(tree([4, 7, 2, 9, 6, 3, 1]))
    assert f([1, 2]) == shape(tree([1, None, 2]))
    assert f([1]) == (1, None, None)
    assert f([]) is None
