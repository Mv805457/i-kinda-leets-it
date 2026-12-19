class Solution:
    def pivotInteger(self, n: int) -> int:
        a = list(range(n+1))
        for b in range(1, n+1):
            p1 = a[:b+1]
            p2 = a[b:]
            if sum(p1) == sum(p2):
                return b
        return -1