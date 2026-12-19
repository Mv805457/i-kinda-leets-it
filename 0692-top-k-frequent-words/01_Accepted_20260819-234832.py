class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        l=[]
        t=set()
        for i in words:
            if i not in t:
                t.add(i)
                l.append([1,i])
            else:
                for j in l:
                    if j[1]==i:
                        j[0]+=1
        l.sort(key=lambda x:(-x[0],x[1]))
        t=[]
        for i in range(k):
            t.append(l[i][1])
        return t