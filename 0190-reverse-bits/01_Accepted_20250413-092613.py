class Solution:
    def reverseBits(self, n: int) -> int:
        bs = bin(n)[2:]
        bs = bs.zfill(32)
        reversed_binary_str = bs[::-1]
        result = int(reversed_binary_str, 2)
        return result
