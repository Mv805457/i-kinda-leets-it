class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        a=set()
        s=0
        for i in nums:
            if i not in a:
                a.add(i)
            else:
                s^= i
        return s

            
