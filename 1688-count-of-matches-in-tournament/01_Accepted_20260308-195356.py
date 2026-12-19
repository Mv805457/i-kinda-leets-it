class Solution:
    c=0
    def numberOfMatches(self, n: int) -> int:
        
        if(n==1):
            return int(self.c)
        elif(n%2==0):
            self.c+=n/2
            return self.numberOfMatches(n/2)
        self.c+=(n-1)/2
        return self.numberOfMatches((n-1)/2+1)