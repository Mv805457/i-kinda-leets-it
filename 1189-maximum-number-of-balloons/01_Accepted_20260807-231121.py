class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        b=0
        a=0
        l=0
        o=0
        n=0
        for i in text:
            if i=="b":
                b+=1
            if i=="a":
                a+=1
            if i=="l":
                l+=1
            if i=="o":
                o+=1
            if i=="n":
                n+=1
        c=0
        for i in range(b):
            if(b <1 or a<1 or n<1 or l<2 or o<2):
                exit
            else:
                b-=1
                a-=1
                n-=1
                l-=2
                o-=2
                c+=1
        return c
                