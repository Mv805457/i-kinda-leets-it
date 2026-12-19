class Solution:
    def sumDivisibleByK(self, nums: List[int], l: int) -> int:
        k=[0]*101
        n=0
        t=set()
        for i in nums:
            k[i]+=1
        for i in nums:
            if(k[i] % l==0 and i not in t):#1 2 2 3 3 3 3 4
                n+=sum([i]*k[i])   #n+=sum of []
                t.add(i)
        return n

