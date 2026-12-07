class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxWater = 0
        left = 0
        right = len(heights) -1
        while right > left:
            height = min(heights[left],heights[right])
            width = right - left

            currArea = height*width
            maxWater = max(maxWater, currArea)

            # poiner logic
            if heights[left] >= heights[right]:
                right -= 1
            else:
                left += 1
        return maxWater

        