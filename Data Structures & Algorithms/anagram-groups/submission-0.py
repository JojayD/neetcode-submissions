class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = {}

        for word in strs:
            cur = word
            cur_word_str = [0]*26
            for char in cur:
                char_ord = ord(char)-ord('a')
                cur_word_str[char_ord] += 1
            if tuple(cur_word_str) not in hash:
                hash[tuple(cur_word_str)] = [cur]
            else:
                hash[tuple(cur_word_str)].append(cur)
        
        return list(hash.values())
