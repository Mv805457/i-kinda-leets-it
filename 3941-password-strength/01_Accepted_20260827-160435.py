class Solution:
    def passwordStrength(self, st: str) -> int:
        a=["abcdefghijklmnopqrstuvwxyz","ABCDEFGHIJKLMNOPQRSTUVWXYZ","0123456789","!@#$"]
        s=0
        t=set()
        for i in st:
            if i not in t:
                t.add(i)
                if i in a[0]:
                    s+=1
                elif i in a[1]:
                    s+=2
                elif i in a[2]:
                    s+=3
                elif i in a[3]:
                    s+=5
                else:
                    continue
        return s

