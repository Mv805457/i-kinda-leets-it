class Solution:
    def reverseDegree(self, s: str) -> int:
        j=0
        for i in range(len(s)):
            j+=(26+97-ord(s[i]))*(i+1)
        return j

