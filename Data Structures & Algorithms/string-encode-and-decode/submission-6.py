class Solution:

    def encode(self, strs: List[str]) -> str: # o of w time where w is words, o of 1 extra space o of n auxilaryspace LxW space longest word times words
        finalStr = ''
        for word in strs:
            wordLen = str(len(word))
            finalStr +=(wordLen +'@'+ word)
        return finalStr

    def decode(self, s: str) -> List[str]: #o of s time where s is all chars o of wxL words spacce in res other then that o of 1 space
        pointer = 0
        result = []
        while pointer < len(s):
            wordCount = ''
            while pointer < len(s) and s[pointer] != '@':
                wordCount += s[pointer]
                pointer += 1
            pointer += 1 # past delimiter
            wordCountInt = int(wordCount)
            word = ''
            end = pointer + wordCountInt
            while pointer in range(end):
                word += s[pointer]
                pointer += 1
            result.append(word)
        return result
