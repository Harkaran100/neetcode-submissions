class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashMap = {}
        for index in range(len(nums)):
            secondVal = target - nums[index]
            if secondVal in hashMap:
                secondIndex = hashMap[secondVal]
                return list([secondIndex,index])
            # add to hashmap
            hashMap[nums[index]] = index

