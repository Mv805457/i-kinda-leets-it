class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        t=0
        for i in nums:
            s=str(i)
            if(str(digit) in s):
                for j in s:
                    if(j==str(digit)):
                        t+=1
        return t