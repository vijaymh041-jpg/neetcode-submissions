class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr = []
        res = []
        result = 0
        count=0
        idx = 0
        for i in range(len(s)):
            if s[i] not in arr:
                arr.append(s[i])
                count+=1
            else:
                res.append(count)
                count=1
                arr = []
                arr.append(s[-1])
            res.append(count)
            result = max(res)

        return result
        
        