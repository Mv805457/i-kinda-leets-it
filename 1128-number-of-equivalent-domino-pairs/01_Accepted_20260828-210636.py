class Solution:
    def numEquivDominoPairs(self, d: List[List[int]]) -> int:
        q=dict()
        for i in d:
            i=tuple(sorted(i))
            if i not in q:
                q[i]=1
            else:
                q[i]+=1
        s=0
        for i in q:
            s+=q[i]*(q[i]-1)//2
        return s