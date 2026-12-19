class Solution:
    def finalValueAfterOperations(self, ope: List[str]) -> int:
        s=0
        for i in ope:
            if i=="--X" or i=="X--":
                s-=1
            else:
                s+=1
        return s