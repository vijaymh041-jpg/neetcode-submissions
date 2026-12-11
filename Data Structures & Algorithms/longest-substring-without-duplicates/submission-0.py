class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr = []
        count=0
        result=0
        for i in range(len(s)):
            if s[i] not in arr:
                arr.append(s[i])
                count+=1
            else:
                if count>=result:
                    result=count
                    count=0
                    arr=[]
        if count>result:
            return count
        return result
        