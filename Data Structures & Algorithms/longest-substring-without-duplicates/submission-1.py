class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # First the goal is to find in the longest consectutive string without any repeating characters

        #We can first look at this example
        # xyzzz
        # the answer here would be 3 right? yes
        # edge cases, can there be any numbers, ddmumb question but contains ascii chatacters 
        # we can return 1 if a string length is 1: saves us like a ms

        #Im thinking of the solution we can do is O(n) time and space complexity
        # We can use a sliding window because we are trying to find something within that window the longest we can also use a set to figure this out as well 

        char_set = set()
        longest = 0
        l = 0
        for r in range(len(s)):
            while s[r] in char_set:
                char_set.remove(s[l])
                l+=1
            char_set.add(s[r])
            longest = max((r-l+1), longest)
        return longest

            
            
            
            