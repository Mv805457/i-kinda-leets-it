class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        i=list(str(n))
        b=[]
        for j in range(len(i)):
            if(i[j]=="0"):
                continue
            b.append(int(i[j])*(pow(10,len(i)-1-j)))
        return b