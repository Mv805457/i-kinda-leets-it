class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        if n < 10:
            return n
        s = [0] * 10
        for i in str(n):
            s[int(i)] += 1
        m = len(str(n))
        n = -1
        for i in range(10):
            if s[i] != 0 and (n == -1 or s[i] < m):
                m = s[i]
                n = i
        return n
