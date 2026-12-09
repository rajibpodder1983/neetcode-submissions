class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return "".join(sorted(s)) == "".join(sorted(t))
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)
        