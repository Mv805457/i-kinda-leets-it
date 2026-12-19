class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        j=max(arr)
        n=[]
        for i in range(1,j):
            if(i not in arr):
                n.append(i)
        if(k>len(n)-1):
            m=1
            while(k!=len(n)-1):
                n.append(j+m)
                m=m+1
        return n[k-1]