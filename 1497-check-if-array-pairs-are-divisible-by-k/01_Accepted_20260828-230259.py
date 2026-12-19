class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        d=dict()
        for i in arr:
            j=i%k
            if j not in d:
                d[j]=[i]
            else:
                d[j].append(i)
        t=set()
        for i in d:
            if i not in t:
                j=(k-i)%k
                if i==j:
                    if len(d[i])%2!=0:
                        return False
                else:
                    if j not in d or len(d[i])!=len(d[j]):
                        return False
                t.add(i)
                t.add(j)
        return True