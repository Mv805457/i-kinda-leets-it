class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        s = 0
        for row in grid:
            m = max(row)
            mn = min(row)
            # Case 1: All negative
            if m < 0:
                s += len(row)
                continue
            # Case 2: All non-negative
            if mn >= 0:
                continue
            
            # Binary search for first negative
            l, h = 0, len(row) - 1
            while l <= h:
                mid = (l + h) // 2
                if row[mid] < 0:
                    h = mid - 1
                else:
                    l = mid + 1
            s += len(row) - l  # l is first negative index
        return s
