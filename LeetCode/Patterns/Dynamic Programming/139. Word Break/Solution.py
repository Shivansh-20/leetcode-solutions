class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        wordDict = set(wordDict)
        memo = {}
        def helper(start):
            if start == len(s): #s is exhausted
                return True        
            if start in memo:
                return memo[start]
            for word in wordDict: #why cheking dict not s
                if s[start:start+len(word)] == word:
                    if helper(start+len(word)): 
                        memo[start] = True
                        return True
            memo[start] = False
            return False
        return helper(0)
        