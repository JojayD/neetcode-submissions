class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # act, cat I would ask what the heck an anagram and is my understanding correct
        # could there be any numbers or is it just alphabet characters
        #output
        # Space complexity O(n) Time complexity O(n)
        dic = {}

        # (0,0,0,0,0,0,0,0) ord('a')

        for word in strs:
            char_arr = [0]*26
            for char in word:
                cur_char = ord(char)-ord('a')
                char_arr[cur_char] += 1
            tup_char_arr = tuple(char_arr)
            if tup_char_arr not in dic:
                dic[tup_char_arr] = [word]
            else:
                dic[tup_char_arr].append(word)
        
        return [val for val in dic.values()]