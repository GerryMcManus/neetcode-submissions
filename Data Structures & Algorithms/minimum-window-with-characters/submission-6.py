class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left = 0
        right = 0
        dic = dict()
        dic2 = dict()
        numSatisfied = 0
        bestL, bestR = 0, -1
        for char in t:
            if char in dic:
                dic[char] += 1
            else:
                dic[char] = 1
        while (right < len(s)):
            c = s[right]
            if c in dic:
                if c in dic2:
                    dic2[c] += 1
                else: 
                    dic2[c] = 1
                if dic2[c] == dic[c]:
                    numSatisfied += 1
            while numSatisfied == len(dic):
                if bestR - bestL == -1:
                    bestR = right
                    bestL = left
                if right-left < bestR - bestL:
                    bestR = right
                    bestL = left
                c = s[left]
                if c in dic2:
                    if dic2[c] == 1:
                        dic2.pop(c)
                        numSatisfied -= 1
                    else:
                        dic2[c] -= 1
                        if dic2[c] < dic[c]:
                            numSatisfied-= 1
                left += 1
            right += 1
        if bestR - bestL == -1:
            return ""
        return s[bestL:bestR+1]