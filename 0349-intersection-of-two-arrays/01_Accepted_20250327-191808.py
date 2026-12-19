class Solution:
    def intersection(self, n1: List[int], n2: List[int]) -> List[int]:
        a=set(n1)
        b=set(n2)
        l=[]
        for i in a:
            if i in b:
                l.append(i)
        return l