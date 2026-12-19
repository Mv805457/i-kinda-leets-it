class Solution:
    def finalPositionOfSnake(self, n: int, commands: List[str]) -> int:
        grid = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                grid[i][j] = (i * n) + j
        posi=0
        posj=0
        for i in commands:
            if(i=="RIGHT"):
                posi+=1
            if(i=="LEFT"):
                posi-=1
            if(i=="UP"):
                posj-=1
            if(i=="DOWN"):
                posj+=1
        return grid[posj][posi]