class Solution:
    def thirdMax(self, n: List[int]) -> int:
        s=set(n)
        nums=list(s)
        if len(nums)>2:
            for _ in range(2):
                max_index = 0
                for j in range(len(nums)):
                    if nums[j] > nums[max_index]:
                        max_index = j
                nums.pop(max_index)
            z=-9223372036854775807

            for i in nums:
                if i>z:
                    z=i
            return z
        else:
            z=-9223372036854775807
            for i in nums:
                if i>z:
                    z=i
            return z

