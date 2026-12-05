class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # see how many of same + k  we can fit, compare with max
        left = 0
        right = 0
        runningMap = {}
        maxLongest = 0
        while right < len(s):
            if s[right] not in runningMap:
                runningMap[s[right]] = 0
            runningMap[s[right]] += 1

            highestFreq = max(runningMap.values())

            if (right - left + 1) <= highestFreq + k: # valid
                maxLongest = max(maxLongest,right - left + 1)
            else: #invald
                while (right - left + 1) > highestFreq + k:
                    runningMap[s[left]] -= 1
                    left += 1
                    highestFreq = max(runningMap.values())
            right += 1
        return maxLongest
            

        