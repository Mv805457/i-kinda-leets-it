class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:
        a=original
        while(a in nums):
            a*=2
        return a