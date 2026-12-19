class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        l=-1001
        for i in nums:
            if (-1*i in nums):
                l=max(l,i)
        if(l==-1001):
            return -1
        return l