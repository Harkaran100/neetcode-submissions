class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = 1
        zero_count = 0
        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                totalProduct *= num
        if zero_count >= 2:
            return [0] * len(nums)
        result = []
        for num in nums:
            if zero_count == 1 and num == 0: 
                result.append(totalProduct)
            elif zero_count == 1:
                result.append(0)
            else:
                result.append(totalProduct // num)
        return result

        