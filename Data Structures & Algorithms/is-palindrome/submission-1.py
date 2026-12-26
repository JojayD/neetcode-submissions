class Solution:
    def isPalindrome(self, s: str) -> bool:
        #question are we only doing charaters and numbers
        #are there capital letters or any other random string characters in here
        #will there be a case if there are no characters 
        # what will we be returning: ans a boolean
        # assuming that spaces will not be included so we will have to compress the spaces

        #the first thing I would think to do is get rid of the uncessary items in the string for example anything that isalnum is not going to be considered

        new_str = [el.lower() for el in s if el.isalnum()] 

        # we can return array early if length is less than 2 or 1 is fine 

        if len(new_str) == 1:
            return True
        
        l, r = 0, len(new_str)-1

        while l < r:
            if new_str[l] != new_str[r]:
                return False
            l+=1 
            r-=1
        return True
