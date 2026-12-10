class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        arr = [0] * 26
        p0 = 0
        p1 = 0
        maxFreq = 0
        longestLength = 0
        while (p1 < len(s)):
            num = ord(s[p1])
            arr[self.convertToArray(num)] += 1
            maxFreq = max(maxFreq, arr[self.convertToArray(num)])
            p1 += 1

            if (p1 - p0 - 1 - maxFreq >= k):
                print(p0)
                num = ord(s[p0])
                arr[self.convertToArray(num)] -= 1
                p0 += 1
            longestLength = max(longestLength, p1 - p0)
        return longestLength
                
    def convertToArray(self, num: int):
        return num - ord('A')
