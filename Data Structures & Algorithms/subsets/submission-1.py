class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        def dfs(i):
            if i == len(nums):
                result.append(path.copy())
                return
            # choose current
            path.append(nums[i])
            dfs(i+1)

            #skip current
            path.pop()
            dfs(i+1)


        dfs(0)
        return result

        