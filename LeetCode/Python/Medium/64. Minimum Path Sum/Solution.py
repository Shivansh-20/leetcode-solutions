class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        memo = {}
        def helper(i,j):
            if i == m - 1 and j == n - 1:
                return grid[i][j]
            if i >= m  or j >= n:
                return(inf)
            if (i,j) in memo:
                return memo[(i,j)]
            down = helper(i+1,j)
            right = helper(i,j+1)
            ans = grid[i][j] + min(down,right)
            memo[(i,j)] = ans
            return ans
        return helper(0,0)



        