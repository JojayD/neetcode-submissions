class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # goal is to group words that have the same character amounts
        # act cat 
        # are there any possiblities for numbers 
        # usually at the end we would say the runtime complexity and space complexity,
        # O(n) and O(n)

        dic = {}

        for word in strs:
            w = [0]*26
            for char in word:
                cur_char = ord(char) - ord('a')
                w[cur_char] += 1
            new_tup = tuple(w)
            if new_tup not in dic:
                dic[new_tup]=[word]
            else:
                dic[new_tup].append(word)
        
        

        return [el for el in dic.values()]