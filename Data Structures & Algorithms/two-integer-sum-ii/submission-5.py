class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # given array of ints in ascending
        # return he indcies (1st index) of 2 nums
        # such that they add to target and not same index

        # use 2 pointer
        # if go over target move up left
        # if are under move up right
        # when we get to target check they are not the same
        left = 0
        right = len(numbers) -1
        while right != left:
            currentNum = numbers[left] + numbers[right]
            if currentNum == target: 
                if left != right:
                    return[left+1,right+1]
            elif currentNum > target:
                right -= 1
            else:
                left += 1
            

        