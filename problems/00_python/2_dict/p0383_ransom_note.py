"""383. Ransom Note (Easy)
https://leetcode.com/problems/ransom-note/

Ghép được ransomNote từ các chữ trong magazine không? Mỗi chữ dùng một lần.
Luyện: đếm rồi trừ dần, xử lý key không tồn tại.
"""


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ...


def test_ransom_note():
    f = Solution().canConstruct
    assert f("aa", "aab") == True
    assert f("aa", "ab") == False
    assert f("a", "b") == False
