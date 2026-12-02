class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [None] * (amount + 1)
        dp[0] = 0
        def helper(x):
            if dp[x] is not None:
                return dp[x]
            best = float('inf')
            for i in coins:
                if i <= x:
                    result = 1 + helper(x - i)
                    best = min(best, result)
            dp[x]  = best
            return dp[x]
        answer = helper(amount)
        return -1 if answer == float('inf') else answer
                
                

        