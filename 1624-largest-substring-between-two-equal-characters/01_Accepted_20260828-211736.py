class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        d=dict()
        t=set()
        j=0
        for i in s:
            if i not in t:
                d[i]=[j]
                t.add(i)
            else:
                d[i].append(j)
            j+=1
        l=[]
        for i in d:
            if(len(d[i])>1):
                l.append(i)
        if(len(l)==0):
            return -1
        else:
            m=-1
            for i in l:
                t=d[i][0]
                tt=d[i][-1]
                m=max(m,tt-t-1)
        return m
