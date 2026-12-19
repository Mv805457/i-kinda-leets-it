class Solution:
    def longestSquareStreak(self, nums: List[int]) -> int:
        s=set(nums)
        l=0
        for i in nums:
            c=1
            x=i
            while x * x in s:
                x=x*x
                c+=1
            l=max(l,c)
        return l if l >= 2 else -1