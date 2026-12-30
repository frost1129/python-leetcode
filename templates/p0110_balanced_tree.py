"""110. Balanced Binary Tree (Easy)
https://leetcode.com/problems/balanced-binary-tree/

Tại mọi node, chiều cao hai nhánh con có lệch nhau không quá 1 không?
"""

from lc import TreeNode, tree


class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        ...


def test_is_balanced():
    f = lambda values: Solution().isBalanced(tree(values))
    assert f([3, 9, 20, None, None, 15, 7]) == True
    assert f([1, None, 2, None, 3]) == False
    assert f([1, 2, 2, 3, None, None, 3, 4, None, None, 4]) == False  # the root alone looks fine
    assert f([]) == True
