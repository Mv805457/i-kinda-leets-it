class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        t=min(nums)
        s=max(nums)
        if(len(set(nums))<=2):
            return -1
        else:
            for i in nums:
                if(i!=t and i!=s):
                    return i