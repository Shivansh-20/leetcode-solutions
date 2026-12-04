class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # which method? -> tabularization, calculating one by one in seq subproblems
        #dp here -> longest subsequnce(one value) ending at index i
        dp = [1] * len(nums)
        for i in range(len(nums)): #use  j in range i is wrong right 
            for j in range(0,i): #range accept len value and range too right 
                if nums[j] < nums[i]: #what if equal
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
        