class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        s=0
        for i in nums:
            if i<10:
                s+=i
                continue
            else:
                a=""
                b=max(list(str(i)))
                a=b*len(str(i))
                s+=int(a)
        return s

