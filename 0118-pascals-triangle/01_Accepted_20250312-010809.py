class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        m = 1
        k = [[1], [1, 1]]
        if numRows == 1:
            return ([k[0]])
        elif numRows == 2:
            return (k)
        else:
            for i in range(2, numRows):
                row = [1]
                for j in range(1, i):
                    row.append(k[i-1][j-1] + k[i-1][j])
                row.append(1)
                k.append(row)
            return(k) 

