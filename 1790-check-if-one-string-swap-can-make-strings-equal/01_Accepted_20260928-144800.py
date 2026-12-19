class Solution(object):
    def areAlmostEqual(self, s1, s2):
        i,j,c=-1,-1,0
        for k in range(0, len(s1)):
            if s1[k]!=s2[k]:
                c+=1
                if i==-1: i=k
                elif j==-1: j=k
        if c==0: return True
        elif c==2 and s1[i]==s2[j] and s1[j]==s2[i]: return True
        return False