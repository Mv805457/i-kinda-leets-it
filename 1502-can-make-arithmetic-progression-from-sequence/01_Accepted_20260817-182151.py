class Solution:
    def canMakeArithmeticProgression(self, arr: List[int]) -> bool:
        arr.sort()
        l=[]
        a=0
        k=0
        for i in arr:
            if(a==0):
                a+=1
                continue
            l.append(arr[k]-i)
            k+=1
        t=set(l)
        if(len(t)==1):
            return True
        return False