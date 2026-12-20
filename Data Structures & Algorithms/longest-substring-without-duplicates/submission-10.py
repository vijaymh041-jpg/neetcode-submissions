class Solution:

    def lengthOfLongestSubstring(self, s: str) -> int:
        arr = []
        result = 0

        for char in s:
            if char in arr:
                idx = arr.index(char)
                arr = arr[idx + 1 :]
            arr.append(char)
            result = max(result, len(arr))

        return result


