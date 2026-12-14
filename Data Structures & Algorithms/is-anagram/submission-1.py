class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return {x: s.count(x) for x in set(s)} == {x: t.count(x) for x in set(t)}