class Solution:

    def setZeroes(self, matrix: List[List[int]]) -> None:
        def setr(m):
            for i in range(len(matrix[m])):
                matrix[m][i] = 0

        def setc(n):
            for i in range(len(matrix)):
                matrix[i][n] = 0

        def check(m, n, k):
            if (m, n) in k:
                return False
            return True

        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        k = set()
        o=set()
        for i in range(m):
            for j in range(n):
                if matrix[i][j]==0:
                    o.add((i,j))
        for i in o:
            setr(i[0])
            setc(i[1])