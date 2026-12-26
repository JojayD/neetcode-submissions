class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #so anagrams are by defintion in my own words is a word that contains the same exact characters as another word, 
        #you can group cat with tac which would be considered an anagram

        #my first questions is will each word in the contain a-z characters only
        #can a list contain no strings

        #my first intuitions is to use a dictionary for this

        dic = {}

        for word in strs:
            w = [0]*26
            for char in word:
                c_ord = ord(char)-ord("a")
                w[c_ord] += 1
            tup_w = tuple(w)
            if tup_w not in dic:
                dic[tup_w] = [word]
            else:
                if tup_w in dic:
                    dic[tup_w].append(word)
        
        return [vals for vals in dic.values()]
                    