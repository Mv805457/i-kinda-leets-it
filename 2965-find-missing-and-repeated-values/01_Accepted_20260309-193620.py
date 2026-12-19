class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        rec ,miss = 0,0
        b = [0]*(len(grid)**2 + 1)
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                num = grid[i][j]
                b[num] += 1
                if b[num] == 2:
                    rec = num
        for i in range(1, len(b)):
            if b[i] == 0:
                miss = i
        return [rec, miss]