class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        l=[0]*(max(nums)+1)
        for i in nums:
            l[i]+=1
        t=max(l)
        s=0
        for i in l:
            if(i==t):
                s+=i
        return s