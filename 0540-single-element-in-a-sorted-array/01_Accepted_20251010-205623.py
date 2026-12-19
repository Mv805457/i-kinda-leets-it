class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        l, h = 0, n - 1
        while True:
            mid = (h + l) // 2
            if mid == 0 or mid == n - 1:
                return nums[mid]
            if nums[mid] == nums[mid - 1]:
                if mid % 2 == 0:
                    h = mid - 2
                else:
                    l = mid + 1
            elif nums[mid] == nums[mid + 1]:
                if mid % 2 == 0:
                    l = mid + 2
                else:
                    h = mid - 1
            else:
                return nums[mid]
