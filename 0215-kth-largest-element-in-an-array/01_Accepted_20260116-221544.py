class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        mn = min(nums)
        mx = max(nums)
        offset = -mn
        freq = [0] * (mx - mn + 1)
        for num in nums:
            freq[num + offset] += 1
        for i in range(len(freq) - 1, -1, -1):
            k -= freq[i]
            if k <= 0:
                return i - offset