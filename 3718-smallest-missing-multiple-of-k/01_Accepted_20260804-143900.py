class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        a=1
        while(True):
            if(a*k not in nums):
                return a*k
            a+=1

