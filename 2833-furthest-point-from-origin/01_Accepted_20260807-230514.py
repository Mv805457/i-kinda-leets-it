class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        lc=0
        rc=0
        dc=0
        for i in moves:
            if i=="L":
                lc+=1
            elif i=="R":
                rc+=1
            else:
                dc+=1
        if(lc>=rc):
            return lc+dc-rc
        else:
            return rc+dc-lc