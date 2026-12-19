class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        a=dict()
        for i in arr:
            for j in arr:
                if(i!=j):
                    a[str([i,j])] = i/j
        so=dict(sorted(a.items(), key=lambda item: item[1]))
        for m in range(len(str(list(so)[k-1]))):
            if str(list(so)[k-1])[m]==" ":
                p1=m
            if str(list(so)[k-1])[m]=="]":
                p2=m

        num1=int(str(list(so)[k-1])[1:p1-1])
        num2=int(str(list(so)[k-1])[p1+1:p2])
        return num1,num2