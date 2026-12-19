class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        if n==1:
            return True
        l,h=0,n-1
        while(l<=h):
            mid=(l+h)//2
            if(mid*mid==n):
                return True
            elif(mid*mid<n):
                l=mid+1
            elif(mid*mid>n):
                h=mid-1
        return False