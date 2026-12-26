class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return 1
            
        # 1. Create the DP table
        dp = [0] * (n + 1)
        
        # 2. Set base cases
        dp[0] = 1
        dp[1] = 1
        
        # 3. Build from the bottom up
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
            
        # 4. Return the final answer
        return dp[n]
        