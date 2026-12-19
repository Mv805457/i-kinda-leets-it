class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if min(nums) >= 0:
            a = [0] * (max(nums) + 1)
            for i in nums:
                a[i] += 1
            b = []
            for i in range(len(a)):
                d = a[i]
                while d != 0:
                    b.append(i)
                    d -= 1
            return b
        else:
            mn = min(nums)
            mx = max(nums)
            a = [0] * (mx - mn + 1)
            for x in nums:
                a[x - mn] += 1
            b = []
            for i in range(len(a)):
                d = a[i]
                while d != 0:
                    b.append(i + mn)
                    d -= 1
            return b
