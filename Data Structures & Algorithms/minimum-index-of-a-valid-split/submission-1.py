class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        # 1 element is dominant in which its more then half the elements
        # length of nums is n
        # find split where dominant element is dominant in both

        # first find dominant elemnt with hashMap

        hashMap = {}
        for num in nums:
            if num not in hashMap:
                hashMap[num] = 0
            hashMap[num] += 1
        dominantVal = max(hashMap, key=hashMap.get)
        firstPortionC = 0

        for traversal in range(len(nums)):
            if nums[traversal] == dominantVal:
                firstPortionC += 1
            if firstPortionC * 2 > traversal + 1:
                possibleAns = traversal
                break
         # traversal += 1 # as we broke before update above.

        secondPortionC = 0
        for traversal2 in range(traversal + 1,len(nums)):
            if nums[traversal2] == dominantVal:
                secondPortionC += 1
        rightLen = len(nums) - (traversal + 1)
        if secondPortionC * 2 > rightLen:    
            return possibleAns
        return -1
        




        

        # traverse through with hashMap from left, when we get dominant as dominant val
        # we save that index
        # we start next hashMap till end, if we ge that dominant val as dominant again we return saved index
        # else return -1

        # time is o of n + o of n space is 3 hashmaps o of n
        