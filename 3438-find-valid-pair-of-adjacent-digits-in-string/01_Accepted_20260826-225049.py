class Solution:
    def findValidPair(self, s: str) -> str:
        d=dict()
        t=set()
        for i in s:
            if(i not in t):
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        if(len(t)==1):
            return ""
        l=[]
        for i in d:
            if int(i)==d[i]:
                l.append(d[i])
        for i in range(len(s)-1):
            if(int(s[i]) in l and int(s[i+1]) in l and s[i]!=s[i+1]):
                return str(s[i])+str(s[i+1])
        return ""