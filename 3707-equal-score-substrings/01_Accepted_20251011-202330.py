class Solution:
    def scoreBalance(self, s: str) -> bool:
        def score(c: str) -> int:
            return ord(c) - ord('a') + 1
        total = sum(score(c) for c in s)
        left = 0
        for i in range(len(s) - 1):
            left += score(s[i])
            if left == total - left:
                return True
        return False
