class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=dict()
        t=set()
        l=[]
        for i in nums:
            if i not in t:
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        for i in d:
            l.append((d[i],i))
        l.sort()
        l=l[-1::-1]
        j=[]
        for i in range(k):
            j.append(l[i][1])
        return j
        