class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        maxSeq = 1
        currSeq = 1
        numsSorted = sorted(nums)
        print(numsSorted)
        for right in range(1,len(nums)):
            if numsSorted[right -1] == (numsSorted[right] -1): # seq
                currSeq += 1
            elif numsSorted[right -1] == numsSorted[right]: # same
                continue
            else:
                currSeq = 1
            maxSeq = max(maxSeq,currSeq)
            


        return maxSeq

        