class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        l=[]
        d=dict()
        t=set()
        for i in arr:
            if i not in t:
                l.append(i)
                t.add(i)
        l.sort()
        i=1
        for a in l:
            d[a]=i
            i+=1
        for i in range(len(arr)):
            arr[i]=d[arr[i]]
        return arr