class Solution:
    def isit(self, n):
        t = n
        while t > 0:
            d = t % 10
            if d == 0 or n % d != 0:
                return False
            t //= 10
        return True
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        ans = []
        for i in range(left, right + 1):
            if self.isit(i):
                ans.append(i)
        return ans
