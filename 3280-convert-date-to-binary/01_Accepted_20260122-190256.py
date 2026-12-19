class Solution:
    def convertDateToBinary(self, date: str) -> str:
        by=bin(int(date[0:4]))[2::]
        bm=bin(int(date[5:7]))[2::]
        bd=bin(int(date[8:10]))[2::]
        return str(by)+"-"+str(bm)+"-"+str(bd)