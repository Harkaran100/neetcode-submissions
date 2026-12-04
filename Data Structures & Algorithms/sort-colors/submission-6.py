class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left = 0
        right = len(nums) -1
        traversal = 0

        while traversal <= right:
            if nums[traversal] == 0:
                tmp = nums[left]
                nums[left] = 0
                nums[traversal] = tmp

                left += 1
                traversal += 1
            elif nums[traversal] == 2:
                tmp = nums[right]
                nums[right] = 2
                nums[traversal] = tmp

                right -= 1
            else: # tmp = nums[left]
                traversal += 1
        