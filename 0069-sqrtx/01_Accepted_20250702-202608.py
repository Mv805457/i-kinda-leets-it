class Solution:
    def mySqrt(self, x: int) -> int:
        l=0
        h=x
        while(l<=h):
            mid=(h+l)//2
            if(mid*mid<x):
                l=mid+1
            elif(mid*mid==x):
                return int(mid)
            else:
                h=mid-1
        return (int)(h)
            