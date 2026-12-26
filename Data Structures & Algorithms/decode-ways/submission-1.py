class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * n
        
        for i in range(n):
            prev = dp[i-1] if i-1 >= 0 else 1
            prev2 = dp[i-2] if i-2 >= 0 else 1

            if int(s[i]) > 0:
                dp[i] = prev
            if i-1>= 0 and int(s[i-1]) != 0 and 10*int(s[i-1]) + int(s[i]) <= 26:
                dp[i] = dp[i] + prev2

        return dp[-1]