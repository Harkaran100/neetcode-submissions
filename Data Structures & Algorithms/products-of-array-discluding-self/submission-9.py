class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_product = 1
        prefixList = []
        for num in nums:
            prefixList.append(prefix_product)
            prefix_product *= num

        postfix_product = 1
        postfixList = []

        for num in nums[::-1]:
            postfixList.append(postfix_product)
            postfix_product *= num
        postfixList.reverse()

        result = []
        for i in range(len(nums)):
            value = prefixList[i] * postfixList[i]
            result.append(value)
        return result

        