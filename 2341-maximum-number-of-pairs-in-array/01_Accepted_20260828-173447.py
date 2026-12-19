class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        d=dict()
        t=set()
        p,np=0,0
        for i in nums:
            if i not in t:
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        for i in d:
            if(d[i]%2==0 and d[i]!=0):
                p+=d[i]//2
                d[i]=0
            elif(d[i]%2==1):
                np+=1
                p+=(d[i]-1)//2
                d[i]=0
        return [p,np]
            
