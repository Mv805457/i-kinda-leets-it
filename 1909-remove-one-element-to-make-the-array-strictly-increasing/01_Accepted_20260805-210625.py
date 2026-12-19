class Solution:
    def canBeIncreasing(self, nums: List[int]) -> bool:
        def check(a):
            l = 0
            for i in range(len(a)):
                if l == 0:
                    l += 1
                    continue
                if a[l] <= a[l - 1]:
                    return l
                l += 1
            return -1
        l = check(nums)
        if l == -1:
            return True
        q1 = nums.copy()
        q1.pop(l)
        if check(q1) == -1:
            return True
        q2 = nums.copy()
        q2.pop(l - 1)
        if check(q2) == -1:
            return True
        return False