class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        route = []
        result = []
        def helper(i):
            if i == len(nums):
                result.append(route.copy())
                return #why not use break or return result will this return take us to return at end
            #include current element
            route.append(nums[i])
            helper(i+1)
            #remove last element from route
            route.pop()
            #exclude current element
            helper(i+1)
        helper(0)
        return result

            