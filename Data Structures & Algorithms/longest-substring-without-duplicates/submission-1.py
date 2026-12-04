class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lets = set()
        longestSize = 0
        p0 = 0
        p1 = 1
        if (s):
            lets.add(s[0])
            longestSize = 1
        while (p1 < len(s)):
            while s[p1] in lets:
                lets.remove(s[p0])
                p0 += 1
            longestSize = max(longestSize, p1 - p0 + 1)
            lets.add(s[p1])
            p1 += 1
        return longestSize


