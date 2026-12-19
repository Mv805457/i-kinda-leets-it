class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        t=s.split(" ")
        print(t)
        o=""
        for i in range(k):
            o+=t[i]+" "
        p=o[:len(o)-1:]
        print(p)
        return p