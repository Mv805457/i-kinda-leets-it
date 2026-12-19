class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        f = sum(i * nums[i] for i in range(n))
        ma = f
        for i in range(1, n):
            f = f + total - n * nums[-i]
            ma = max(ma, f)

        return ma
