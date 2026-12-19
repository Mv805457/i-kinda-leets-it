class Solution:
    def rowcheck(self,b):
        j=0
        k=0
        l=[]
        for i in b:
            m=set()
            l=[]
            for j in i:
                if j !=".":
                    l.append(j)
                    m.add(j)
                if(len(m)!=len(l)):
                    return False
        return True
    def boxcheck(self,b):
        l=[]
        m=set()
        for i in b:
            for j in i:
                if(j!="."):
                    l.append(j)
                    m.add(j)
                if(len(l)!=len(m)):
                        return False
        return True
    def isValidSudoku(self, b: List[List[str]]) -> bool:
        b1=[[b[0][0],b[0][1],b[0][2]],[b[1][0],b[1][1],b[1][2]],[b[2][0],b[2][1],b[2][2]]]
        b2=[[b[0][3],b[0][4],b[0][5]],[b[1][3],b[1][4],b[1][5]],[b[2][3],b[2][4],b[2][5]]]
        b3=[[b[0][6],b[0][7],b[0][8]],[b[1][6],b[1][7],b[1][8]],[b[2][6],b[2][7],b[2][8]]]
        b4=[[b[3][0],b[3][1],b[3][2]],[b[4][0],b[4][1],b[4][2]],[b[5][0],b[5][1],b[5][2]]]
        b5=[[b[3][3],b[3][4],b[3][5]],[b[4][3],b[4][4],b[4][5]],[b[5][3],b[5][4],b[5][5]]]
        b6=[[b[3][6],b[3][7],b[3][8]],[b[4][6],b[4][7],b[4][8]],[b[5][6],b[5][7],b[5][8]]]
        b7=[[b[6][0],b[6][1],b[6][2]],[b[7][0],b[7][1],b[7][2]],[b[8][0],b[8][1],b[8][2]]]
        b8=[[b[6][3],b[6][4],b[6][5]],[b[7][3],b[7][4],b[7][5]],[b[8][3],b[8][4],b[8][5]]]
        b9=[[b[6][6],b[6][7],b[6][8]],[b[7][6],b[7][7],b[7][8]],[b[8][6],b[8][7],b[8][8]]]
        c=self.rowcheck(b)
        if(c==False):
            return False
        t = list(map(list, zip(*b)))
        d=self.rowcheck(t)
        if(d==False):
            return False
        e1=self.boxcheck(b1)
        if(e1==False):
            return False
        e2=self.boxcheck(b2)
        if(e2==False):
            return False
        e3=self.boxcheck(b3)
        if(e3==False):
            return False
        e4=self.boxcheck(b4)
        if(e4==False):
            return False
        e5=self.boxcheck(b5)
        if(e5==False):
            return False
        e6=self.boxcheck(b6)
        if(e6==False):
            return False
        e7=self.boxcheck(b7)
        if(e7==False):
            return False
        e8=self.boxcheck(b8)
        if(e8==False):
            return False
        e9=self.boxcheck(b9)
        if(e9==False):
            return False
        return c and d and e1 and e2 and e3 and e4 and e5 and e6 and e7 and e8 and e9
