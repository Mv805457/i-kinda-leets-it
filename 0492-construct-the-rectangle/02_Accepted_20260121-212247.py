class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        l = []
        for i in range(1,int(area**0.5) + 1):
            if area % i == 0:
                l.append(i)
                l.append(int(area//i))
        l.sort()
        return[l[len(l)//2], l[len(l)//2-1]]