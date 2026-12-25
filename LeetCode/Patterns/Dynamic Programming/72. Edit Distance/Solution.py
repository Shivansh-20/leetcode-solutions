class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)
        memo = {}
        def helper(i,j):
            if i == m :
            # First string exhausted: insert remaining characters
                return n - j
            if j == n:
        # Second string exhausted: delete remaining characters            
                return m - i
            # Reuse previously calculated subproblem
            if (i,j) in memo:
                return memo[(i,j)]
            if word1[i] == word2[j]:
            # Characters match: advance both without operation cost
                ans = helper(i+1,j+1) #no operation counted
            else:
                dele = helper(i+1,j)
                ins = helper(i,j+1) 
                rep = helper(i+1,j+1)
                # Minimum remaining cost + current operation
                ans = 1 + min(ins,dele,rep) 
            memo[i,j] = ans
            return ans
        return helper(0,0)