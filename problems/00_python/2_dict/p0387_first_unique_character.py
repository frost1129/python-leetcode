"""387. First Unique Character in a String (Easy)
https://leetcode.com/problems/first-unique-character-in-a-string/

Chỉ số của ký tự đầu tiên chỉ xuất hiện một lần, không có thì -1.
Luyện: duyệt hai lượt: đếm trước, tra sau.
"""


class Solution:
    def firstUniqChar(self, s: str) -> int:
        ...


def test_first_unique():
    f = Solution().firstUniqChar
    assert f("leetcode") == 0
    assert f("loveleetcode") == 2
    assert f("aabb") == -1
