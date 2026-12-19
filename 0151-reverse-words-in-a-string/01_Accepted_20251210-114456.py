class Solution:
    def reverseWords(self, s: str) -> str:
        a=s.split()
        s=""
        a,j=a[::-1],0
        for i in a:
            if(j==0):
                s=s+i
                j=j+1
                continue
            s=s+" "+i
        return s