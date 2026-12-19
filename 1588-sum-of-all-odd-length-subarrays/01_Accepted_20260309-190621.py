class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        s,o = 0,1
        while o <= len(arr):
            st = 0
            while st + o <= len(arr):
                s += sum(arr[st:st+o])
                st += 1
            o += 2      
        return s