"""104. Maximum Depth of Binary Tree (Easy)
https://leetcode.com/problems/maximum-depth-of-binary-tree/

Số node trên đường dài nhất từ gốc tới lá.
"""

from lc import TreeNode, tree


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        ...


def test_max_depth():
    f = lambda values: Solution().maxDepth(tree(values))
    assert f([3, 9, 20, None, None, 15, 7]) == 3
    assert f([1, None, 2]) == 2
    assert f([]) == 0
