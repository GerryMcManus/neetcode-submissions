class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        nums1 = {}
        n2 = {}
        for letter in s:
            if letter in nums1:
                nums1[letter] += 1
            else:
                nums1[letter] = 0
        for letter in t:
            if letter in n2:
                n2[letter] += 1;
            else:
                n2[letter] = 0;
        if len(nums1) > len(n2):
            for key in nums1:
                if key in n2:
                    if (nums1[key] != n2[key]):
                        return False
                else:
                    return False
        else:
            for key in n2:
                if key in nums1:
                    if (nums1[key] != n2[key]):
                        return False
                else:
                    return False
        return True;