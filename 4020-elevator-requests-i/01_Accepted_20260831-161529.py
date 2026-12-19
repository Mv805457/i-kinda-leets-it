class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        s=0
        c=0
        for i in requests:
            s+=abs(i-c)
            c=i
        return s