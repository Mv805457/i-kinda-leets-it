class Solution:
    def distributeCandies(self, candyType: List[int]) -> int:
        a=set(candyType)
        return min(len(candyType)//2,len(a))