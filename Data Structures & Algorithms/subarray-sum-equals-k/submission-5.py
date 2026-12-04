class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # given array of ints and int k
        # return number of subarrays whos sum = k
        # a subarray is contigous so cannot sort 
        # intally a n2 time complexty sol comes to mind
        count = 0
        hashMap = {
            0:1
        } # runningSums up until all indexes
        runningSum = 0
        for i in nums:
            runningSum += i
            if runningSum - k in hashMap:
                count += hashMap[runningSum - k]
            # add to hashMap
            if runningSum not in hashMap:
                hashMap[runningSum] = 0
            hashMap[runningSum] += 1
        return count



        