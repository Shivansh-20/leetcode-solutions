class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        #same concept we used in Word Break: different recursive choices can arrive at the same subproblem.
        memo = {}
        def helper(i,j):
            if i == m - 1 and j == n- 1: #and
                return 1
            if i >= m or j >= n: #or
                return 0
            if (i,j) in memo:
                return memo[i,j]
            down = helper(i+ 1, j)
            right = helper(i, j + 1)
            ans = down + right
            memo[i,j] = ans #not a func do not use ()
            return ans
        return helper(0,0)








        