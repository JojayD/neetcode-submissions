class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        Approach we can use an array to essentially figure out which of these characters are in the array using a tuple as the key and storing the word in an array and then returning all of those
        """
        
        # {(2,): [act, cat]}
        hash_map={}

        for word in strs:
            break_down = 26 * [0]
            for char in word:
                c = ord(char)-ord('a')
                break_down[c]+= 1
            tup = tuple(break_down)
            if tup not in hash_map:
                hash_map[tup] = [word]
            else:
                hash_map[tup].append(word)
        return list(hash_map.values())
        
