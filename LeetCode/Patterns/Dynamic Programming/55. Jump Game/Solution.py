class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        goal = n - 1
        for i in range(n-2,-1,-1):
            rp = i + nums[i]
            if rp >= goal:
                goal = i
        return goal == 0