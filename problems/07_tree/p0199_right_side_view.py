"""199. Binary Tree Right Side View (Medium)
https://leetcode.com/problems/binary-tree-right-side-view/

Đứng bên phải cây nhìn sang, trả về các giá trị thấy được từ trên xuống.
"""

from lc import TreeNode, tree


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        ...


def test_right_side_view():
    f = lambda values: Solution().rightSideView(tree(values))
    assert f([1, 2, 3, None, 5, None, 4]) == [1, 3, 4]
    assert f([1, 2, 3, 4]) == [1, 3, 4]  # the deepest node is on the left
    assert f([1, 2]) == [1, 2]
    assert f([]) == []
