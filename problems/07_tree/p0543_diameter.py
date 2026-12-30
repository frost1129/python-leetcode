"""543. Diameter of Binary Tree (Easy)
https://leetcode.com/problems/diameter-of-binary-tree/

Số cạnh trên đường dài nhất giữa hai node bất kỳ. Đường đó không nhất thiết qua gốc.
"""

from lc import TreeNode, tree


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        ...


def test_diameter():
    f = lambda values: Solution().diameterOfBinaryTree(tree(values))
    assert f([1, 2, 3, 4, 5]) == 3
    assert f([1, 2]) == 1
    assert f([1]) == 0
    assert f([1, 2, None, 3, 4, 5, None, None, 6]) == 4  # does not pass the root
