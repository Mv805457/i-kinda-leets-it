class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        b=nums[-1::-1]
        for i in b:
            nums.append(i)
        return nums