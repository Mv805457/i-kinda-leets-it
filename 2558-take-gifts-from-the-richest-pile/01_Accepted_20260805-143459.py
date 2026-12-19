class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        for i in range(k):
            t=max(gifts)
            s=int(math.floor(math.sqrt(t)))
            for i in range(len(gifts)):
                if(gifts[i]==t):
                    gifts[i]=s
                    break
        return sum(gifts)