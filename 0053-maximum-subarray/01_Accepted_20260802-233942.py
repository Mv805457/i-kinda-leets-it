class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        csum=0
        msum=-2147483648
        for i in nums:
            if(csum<0):
                csum=0
            csum+=i
            msum=max(msum,csum)
        return msum
