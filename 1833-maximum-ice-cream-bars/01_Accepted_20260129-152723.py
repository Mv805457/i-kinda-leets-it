class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        a = [0] * (max(costs) + 1)
        for i in costs:
            a[i] += 1
        s, c = 0, 0
        for i in range(len(a)):
            d = a[i]
            while d != 0:
                if s + i > coins:
                    return c
                s += i
                d -= 1
                c += 1
        return c
