class Solution:
    def reverse(self, x: int) -> int:
        xs = str(x)
        if x < 0:
            xs = xs[1:] 
            xs = '-' + xs[::-1]  
        else:
            xs = xs[::-1]
        res = int(xs)
        if ((res > (2**31 - 1)) or (res < -2**31)):
            return 0
        return res