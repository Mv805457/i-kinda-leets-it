class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        neg=[]
        pos=[]
        full=[]
        for i in nums:
            if i!=0:
                full.append([abs(i),i//abs(i)])
            else:
                full.append([0,1])
        full.sort()
        full=full[-1::-1]
        full=full[0:3]
        nw=min(full)
        s=1
        t=0
        for i in full:
            if i[0]==nw[0] and t==0:
                s*=100000
                t=1
                continue
            s*=i[0]
        return s


            