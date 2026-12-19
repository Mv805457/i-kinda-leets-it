class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        sos=0
        sod=0
        sor=0
        for i in nums:
            if(len(str(i))==1):
                sos+=i
            elif(len(str(i))==2):
                sod+=i
            else:
                sor+=i
        if(sod>(sor+sos) or sos>(sod+sor)):
            return True
        return False
            

            