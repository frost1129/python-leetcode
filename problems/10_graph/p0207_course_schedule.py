"""207. Course Schedule (Medium)
https://leetcode.com/problems/course-schedule/

[a, b] nghĩa là phải học b trước a. Có học hết được không?
"""


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        ...


def test_can_finish():
    f = Solution().canFinish
    assert f(2, [[1, 0]]) == True
    assert f(2, [[1, 0], [0, 1]]) == False
    assert f(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) == True
