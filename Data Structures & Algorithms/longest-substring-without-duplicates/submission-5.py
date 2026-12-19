class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr = []
        res = []
        result = 0
        count=0
        
        for i in range(len(s)):
            if s[i] not in arr:
                arr.append(s[i])
            else:
                res.append(len(arr))
                arr = []
                arr.append(s[i])
            res.append(len(arr))
            result = max(res)

        return result
        
        