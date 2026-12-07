class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums = sorted(nums)
        print(nums)
        
        for i in range(len(nums)):
            if i - 1 >= 0 and nums[i] == nums[i-1]:
                continue
            left = i+1
            right = len(nums) -1
            while right > left:
                if nums[i] + nums[left] + nums[right] == 0:
                    result.append([nums[i], nums[left],nums[right]])
                    left +=1
                    right -= 1
                    # skip duplicates:
                    while left - 1 >= 0 and right > left and nums[left] == nums[left - 1]:
                        left +=1
                    while right + 1 <len(nums) and right > left and nums[right] == nums[right + 1]:
                        right -= 1
                elif nums[i] + nums[left] + nums[right] > 0:
                    right -= 1
                else:
                    left += 1
        return result