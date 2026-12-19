class Solution:
    def minOperations(self, logs: List[str]) -> int:
        s=0
        for i in logs:
            if(i=="../" and s!=0):
                s-=1
            elif(i=="../" and s==0):
                continue
            elif(i=="./"):
                continue
            else:
                s+=1
        if(s<0):
            return 0
        return s