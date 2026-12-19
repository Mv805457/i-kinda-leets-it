class Solution:
    def isFascinating(self, n: int) -> bool:
        s=str(n)+str(2*n)+str(3*n)
        l=[0]*10
        for i in s:
            l[int(i)]+=1
            if(l[int(i)]>1):
                return False
            if(int(i)==0):
                return False
        if(l==[0,1,1,1,1,1,1,1,1,1]):
            return True
            
