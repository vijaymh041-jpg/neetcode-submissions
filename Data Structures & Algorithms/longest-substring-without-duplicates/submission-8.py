class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr = []
        res = []
        result = 0
        
        for i in range(len(s)):
            if s[i] not in arr:
                arr.append(s[i])
            else:
                res.append(len(arr))
                idx = arr.index(s[i])   # Find first occurrence BEFORE clearing
                arr = arr[idx + 1:]     # Keep everything after the duplicate
                arr.append(s[i])        # Add the current character to the new window
            
            res.append(len(arr))
            result = max(res)

        return result
