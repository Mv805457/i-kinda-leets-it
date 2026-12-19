class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        s=set()
        b=dict()
        c="a"
        d=0
        for i in key:
            if i not in s and i!=" ":
                s.add(i)
                b.update({i:chr(ord(c)+d)})
                d+=1
        f=""
        for i in message:
            if i!= " ":
                f+=b[i]
            else:
                f+=" "

        return f
