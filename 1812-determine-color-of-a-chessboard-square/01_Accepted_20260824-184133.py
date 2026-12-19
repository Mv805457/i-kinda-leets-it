class Solution:
    def squareIsWhite(self, c: str) -> bool:
        p="aceg"
        q=c[0]
        r=c[1]
        if(q in p):
            if(int(r)%2==0):
                return True
            return False
        else:
            if(int(r)%2==0):
                return False
            return True