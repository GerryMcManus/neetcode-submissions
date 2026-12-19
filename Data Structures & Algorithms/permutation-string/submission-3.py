class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        p0 = 0
        p1 = 0
        arr = [0] * 26
        arr2 = [0] * 26
        for char in s1:
            arr[ord(char) - ord('a')] += 1
        while (p1 < len(s2)):
            if (p1 - p0 < len(s1)):
                arr2[ord(s2[p1]) - ord('a')] += 1
                p1 += 1
            else:
                arr2[ord(s2[p0]) - ord('a')] -= 1
                p0 += 1
            if arr == arr2:
                return True
        return False
        