"""49. Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/

Gom các từ là đảo chữ của nhau vào cùng nhóm. Thứ tự tùy ý.
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ...


def test_group_anagrams():
    f = lambda strs: sorted(sorted(group) for group in Solution().groupAnagrams(strs))
    assert f(["eat", "tea", "tan", "ate", "nat", "bat"]) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert f([""]) == [[""]]
