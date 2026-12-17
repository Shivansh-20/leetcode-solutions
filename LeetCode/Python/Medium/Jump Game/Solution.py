class Solution:
    def canJump(self, nums: list[int]) -> bool:
        dp = [False] * len(nums)
        n = len(nums)
        dp[n-1] = True
        for i in range(n-2,-1,-1): #mid is -1 to include dp[0] , very imp
            rp = min(n-1,i+nums[i])
            for j in range(i+1,rp+1): #index not value so start at index 2 go to 4 
                if dp[j]:
                    dp[i] = True
                    break
        return dp[0] #undertstand why not i 
