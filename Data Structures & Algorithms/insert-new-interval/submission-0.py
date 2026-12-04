class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        # loop through
        for interval in range(len(intervals)):
            # check if its less then new, then append it
            if intervals[interval][1] < newInterval[0]:
                res.append(intervals[interval])
            elif intervals[interval][0] > newInterval[1]: # next value isnt overlapping
                res.append(newInterval)
                return res + intervals[interval:]
            else: # overlap
                newInterval[0] = min(newInterval[0], intervals[interval][0])
                newInterval[1] = max(newInterval[1], intervals[interval][1])
        res.append(newInterval)
        return res