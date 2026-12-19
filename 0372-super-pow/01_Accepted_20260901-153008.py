class Solution:
    def superPow(self, a: int, b: List[int]) -> int:
        mod = 1337
        x = 0
        for v in b:
            x += v
            x *= 10
        return pow(a, x//10, mod)