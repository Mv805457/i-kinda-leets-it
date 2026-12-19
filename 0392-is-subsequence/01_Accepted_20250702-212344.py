class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        u=""
        v=0
        for i in range(len(s)):
            for j in range(v,len(t)):
                if(t[j]==s[i]):
                    u+=t[j]
                    v=j+1
                    break
        if u==s:
            return True
        else:
            return False