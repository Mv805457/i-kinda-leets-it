class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        m = 0
        count = 0

        def dfs(i, c):
            nonlocal m, count
            if i == len(nums):
                if c == m:
                    count += 1
                elif c > m:
                    m = c
                    count = 1
                return
            dfs(i + 1, c | nums[i])
            dfs(i + 1, c)
        dfs(0, 0)
        return count