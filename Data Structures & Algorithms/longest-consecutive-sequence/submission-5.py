class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # use a set to see if prev val exists in set?
        maxSeq = 0
        currSeq = 0
        hashset = set()
        if len(nums) == 0:
            return 0
        for num in nums:
            hashset.add(num)
        for num in nums:
            if num -1 not in hashset:
                while num + 1 in hashset:
                    currSeq += 1
                    maxSeq = max(maxSeq,currSeq)
                    num = num + 1
                currSeq = 0
        return maxSeq + 1


        