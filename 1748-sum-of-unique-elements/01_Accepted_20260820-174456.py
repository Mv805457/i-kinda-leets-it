class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        l=[0]*101
        s=0
        for i in nums:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]==1):
                s+=i
        return s

