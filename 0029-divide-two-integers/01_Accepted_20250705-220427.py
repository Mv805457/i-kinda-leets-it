class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN, INT_MAX = -2**31, 2**31 - 1
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
        sign=-1 if (dividend < 0) ^ (divisor < 0) else 1
        dvd, dvs = abs(dividend), abs(divisor)
        l, h, ans = 0, dvd, 0
        while l <= h:
            m = (l + h) >> 1 
            if m * dvs <= dvd:
                ans = m 
                l = m + 1 
            else:
                h = m - 1
        res = sign * ans
        return max(INT_MIN, min(INT_MAX, res))
