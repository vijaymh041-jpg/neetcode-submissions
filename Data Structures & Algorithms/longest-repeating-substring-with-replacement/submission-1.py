class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        t = s[0]
        ta = 0
        tb = 0
        if k == 0:
            for i in range(len(s)):
                if s[i] == t:
                    ta += 1
                else:
                    tb +=1
                return max(ta, tb)

        for i in range(len(s)):
            if s[i] == t:
                ta += 1
            else:
                tb +=1
            if s[i] != t:
                if k > 0:
                    k -= 1
                    ta += 1
                    tb -= 1
                else: 
                    return ta
        return ta
             
                    

