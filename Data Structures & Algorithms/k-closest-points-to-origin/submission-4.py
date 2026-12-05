class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # given input of points and int k
        # return k closest points to the orgin (0,0)

        # maintain minheap of sizek
        # when greater then pop them, 
        # hold 2 things in the minheap euxcidliean distance and the points, order by distance
        # at end once gone through entire array points
        # pop all and put points in the res

        # time complexity is o of n x klog k and space is o of for heap + o of k for res
        maxHeap = []
        for point in points:
            euclidean = math.sqrt(((point[0] - 0)**2) + ((point[1] - 0)**2))

            # maxHeap
            heapq.heappush(maxHeap,(-euclidean, point))

            if len(maxHeap) > k:
                heapq.heappop(maxHeap)

        result = []
        while maxHeap:
            point = heapq.heappop(maxHeap)
            result.append(point[1])
        return result

        