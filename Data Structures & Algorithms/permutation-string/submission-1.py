class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = Counter(s1)
        cur = {}
        l = 0
        for r in range(len(s2)):
        

            if s2[r] not in cur:
                cur[s2[r]] = 1
            else:
                cur[s2[r]] = cur.get(s2[r], 0) + 1

            
            if (r-l)+1 > len(s1):
                print(f"Before {cur}")
                if cur[s2[l]] > 1:
                    cur[s2[l]] -= 1
                else:
                    del cur[s2[l]]
                print(f"After {cur}")
                l+=1
            if cur == freq:
                return True

        
        return False
             