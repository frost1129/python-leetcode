"""383. Ransom Note (Easy)
https://leetcode.com/problems/ransom-note/

Ghép được ransomNote từ các chữ trong magazine không? Mỗi chữ dùng một lần.
Luyện: đếm rồi trừ dần, xử lý key không tồn tại.
"""


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(magazine) < len(ransomNote):
            return False
        
        cMagazine = {}
        for c in magazine:
            cMagazine[c] = cMagazine.get(c, 0) + 1

        for c in ransomNote:
            if cMagazine.get(c, 0) == 0:
                return False
            cMagazine[c] -= 1

        return True

def test_ransom_note():
    f = Solution().canConstruct
    assert f("aa", "aab") == True
    assert f("aa", "ab") == False
    assert f("a", "b") == False
