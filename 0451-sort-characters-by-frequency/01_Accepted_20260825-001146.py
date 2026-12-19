class Solution:
    def frequencySort(self, s: str) -> str:
        a=dict()
        t=set()
        for i in s:
            if i not in t:
                t.add(i)
                a[i]=1
            else:
                a[i]+=1
        l=[]
        for i in a:
            l.append((a[i],i))
        l.sort()
        l=l[-1::-1]
        s=""
        for i in l:
            s+=i[1]*i[0]
        
        return s