class Solution:
    def minEatingSpeed(self, p: List[int], hi: int) -> int:
        def check(p, mid, hi):
            s = 0
            for i in p:
                if(i // mid != 0 and i % mid == 0):
                    s+=i//mid
                else:
                    s+=((i//mid)+1)
            if(s > hi):
                return 1
            if(s <= hi):
                return -1
        if(len(p) == hi):
            return max(p)
        p.sort()
        l = 1
        h = max(p)
        mid = 0
        while(l <= h):
            mid = (h + l) // 2
            t = check(p, mid, hi)
            if(t==-1):
                h=mid-1
            else:
                l=mid+1
        return l