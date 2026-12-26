class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # goal is to group all words that are the same by character amount
        # hey is there any numbers at all or is there just characters
        # yeah i think i can do this in one pass I would use a dictinory to hold the keys and values of the charachters
        dic={}

        for word in strs:
            char_arr = [0]*26 #ord(a)-ord(a) = 0
            for char in word:
                cur_char = ord(char)-ord('a') 
                char_arr[cur_char] += 1
            tup_arr = tuple(char_arr)
            if tup_arr not in dic:
                dic[tup_arr]=[word]
            else:
                dic[tup_arr].append(word)
        
        return [val for val in dic.values()]

