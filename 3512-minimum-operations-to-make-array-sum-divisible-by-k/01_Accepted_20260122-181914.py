class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        a=sum(nums)
        if(a%k==0):
            return 0
        elif(a<k):
            return a
        else:
            return a%k