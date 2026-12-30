"""100. Same Tree (Easy)
https://leetcode.com/problems/same-tree/

Hai cây có cùng cấu trúc và cùng giá trị không?
"""

from lc import TreeNode, tree


class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        ...


def test_same_tree():
    f = lambda a, b: Solution().isSameTree(tree(a), tree(b))
    assert f([1, 2, 3], [1, 2, 3]) == True
    assert f([1, 2], [1, None, 2]) == False
    assert f([1, 2, 1], [1, 1, 2]) == False
    assert f([], []) == True
    assert f([], [1]) == False
