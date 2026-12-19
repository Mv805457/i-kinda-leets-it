class Solution:
    def maximizeExpressionOfThree(self, num: List[int]) -> int:
        t=max(num)
        num.remove(t)
        s=max(num)
        q=min(num)
        return t+s-q
