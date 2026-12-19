class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        def dos(i):
            l = []
            j = 1
            while j * j <= i:
                if i % j == 0:
                    l.append(j)
                    if j != i // j:
                        l.append(i // j)
                    if len(l) > 4:
                        return -1
                j += 1
            if len(l) == 4:
                return sum(l)
            return -1
        d = {}
        for i in nums:
            if i not in d:
                d[i] = dos(i)
        s = 0
        for i in nums:
            if d[i] != -1:
                s += d[i]
        return s