class Solution:

    def encode(self, strs: List[str]) -> str:
        finalString = ""
        for stri in strs:
            finalString += str(len(stri)) + "#"
            finalString += stri
        return finalString
    def decode(self, s: str) -> List[str]:
        finalString = []
        num = ""
        currentNum = 0
        for char in s:
            if (currentNum > 0):
                finalString[len(finalString)-1] += char
                currentNum -= 1
            elif (char != "#"):
                num += char
            else:
                currentNum = int(num)
                num = ""
                finalString.append("")
        return finalString