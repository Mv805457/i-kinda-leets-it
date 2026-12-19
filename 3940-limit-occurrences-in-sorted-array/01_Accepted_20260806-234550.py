class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        l=[0]*(max(nums)+1)
        t=[]
        for i in nums:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]>k):
                l[i]=k
            for j in range(l[i]):
                t.append(i)
        return t
