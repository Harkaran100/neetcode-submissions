class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sortedIntervals = sorted(intervals) # nlogn
        if len(intervals) == 1:
            return intervals
        left = 0
        right = 1
        res = []

        currStart = sortedIntervals[left][0]
        currEnd = sortedIntervals[left][1]
        while right in range(len(intervals)):
            if sortedIntervals[right][0] <= currEnd:
                currStart = min(currStart, sortedIntervals[right][0])
                currEnd = max(currEnd,sortedIntervals[right][1])
                right += 1
            else:
                res.append([currStart,currEnd])
                left = right
                currStart = sortedIntervals[left][0]
                currEnd = sortedIntervals[left][1]
                right += 1
        res.append([currStart,currEnd])
        return res
        
        



