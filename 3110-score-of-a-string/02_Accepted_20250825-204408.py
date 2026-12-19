class Solution:
    def scoreOfString(self, s: str) -> int:
        a = [ord(x) for x in s]
        m=0
        for i in range(len(a)):
            if(i==len(s)-1):
                break
            m+=abs(a[i]-a[i+1])
        return m
