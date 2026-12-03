class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # quick check
        if len(s) != len(t):
            return False
        sMap = {}
        tMap = {}
        # populate sMap
        for i in s:
            if i not in sMap:
                sMap[i] = 0
            sMap[i] += 1
        # populate tMap
        for i in t:
            if i not in tMap:
                tMap[i] = 0
            tMap[i] += 1
        if tMap == sMap:
            return True
        return False