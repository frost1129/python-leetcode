"""98. Validate Binary Search Tree (Medium)
https://leetcode.com/problems/validate-binary-search-tree/

Cây có phải là cây tìm kiếm nhị phân không? Mọi giá trị bên trái nhỏ hơn hẳn node, mọi giá trị bên phải lớn hơn hẳn.
"""

from lc import TreeNode, tree


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        ...


def test_is_valid_bst():
    f = lambda values: Solution().isValidBST(tree(values))
    assert f([2, 1, 3]) == True
    assert f([5, 1, 4, None, None, 3, 6]) == False
    assert f([5, 4, 6, None, None, 3, 7]) == False  # 3 sits in the right subtree of 5
    assert f([2, 2]) == False
    assert f([-(2**31)]) == True
