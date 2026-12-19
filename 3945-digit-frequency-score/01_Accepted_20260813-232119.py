class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        l=[0]*10
        s=0
        for i in str(n):
            l[int(i)]+=1
        for i in range(len(l)):
            s+=i*l[i]
        return s