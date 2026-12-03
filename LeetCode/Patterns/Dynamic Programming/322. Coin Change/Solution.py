class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:

        coins.sort()

        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for x in range(1, amount + 1):
            for coin in coins:

                if coin > x:
                    break

                dp[x] = min(dp[x], 1 + dp[x - coin])

        return dp[amount] if dp[amount] <= amount else -1