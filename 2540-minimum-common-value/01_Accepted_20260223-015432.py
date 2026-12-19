class Solution:
    def getCommon(self, nums1: List[int], nums2: List[int]) -> int:
        c = list(set(nums1) & set(nums2))
        if(len(c)>0):
            return min(c)
        else:
            return -1