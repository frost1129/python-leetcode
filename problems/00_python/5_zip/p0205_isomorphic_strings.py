"""205. Isomorphic Strings (Easy)
https://leetcode.com/problems/isomorphic-strings/

Thay từng ký tự của s để được t không? Hai ký tự khác nhau không được thay thành cùng một ký tự.
Luyện: duyệt song song bằng zip, ánh xạ phải đúng cả hai chiều.
"""


class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        ...


def test_isomorphic():
    f = Solution().isIsomorphic
    assert f("egg", "add") == True
    assert f("foo", "bar") == False
    assert f("badc", "baba") == False
