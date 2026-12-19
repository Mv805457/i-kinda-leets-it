class Solution:
    def findTheDifference(self, st: str, tt: str) -> str:
        s = sorted(st)
        t = sorted(tt)
        for i in range(len(s)):
            if s[i] != t[i]:
                return t[i]
        return t[-1]
