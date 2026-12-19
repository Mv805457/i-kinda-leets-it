class Solution:
    def reverseVowels(self, t: str) -> str:
        n=[]
        m=[]
        a=""
        s=list(t)
        for i in range(len(s)):
            if(s[i] in "AEIOUaeiou"):
                m.append(s[i])
                n.append(i)
        for i in range(len(n)//2):
            a=s[n[i]]
            s[n[i]]=s[n[len(n)-i-1]]
            s[n[len(n)-i-1]]=a
        result = ''.join(s)
        return result