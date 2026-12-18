class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        goal = n - 1
        for i in range(n-2,-1,-1):
            rp = i + nums[i]
            if rp >= goal:
                goal = i
        return goal == 0

""" Forward transversal greedy
farthest =  0 #(farthest we could reach from index we have visited so far)
for i in range(len(nums)): #index
    if i > farthest: #checks the farthese we have and index we need 
        return False #if smaller, can't reach return False
    farthest = max(farthest, i + nums[i]) #updated farthest so that we have the most farthest reachable index from positions we have visited
    return True"""
    