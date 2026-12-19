class Solution:
    def countPoints(self, points: List[List[int]], queries: List[List[int]]) -> List[int]:
        s = []
        for j in queries:
            m = 0
            for i in points:
                if (i[0]-j[0])**2 + (i[1]-j[1])**2 <= j[2]**2:
                    m += 1
            s.append(m)
        return s