class Solution:
    def frequencySort(self, s: str) -> str:
        sMap = {}
        for char in s:
            if char not in sMap:
                sMap[char] = 0
            sMap[char] += 1


        maxHeap = [(-freq, char) for char, freq in sMap.items()]
        heapq.heapify(maxHeap)

        result = []
        while maxHeap:
            pair = heapq.heappop(maxHeap)

            result.extend(pair[1] * -pair[0])
        resultStr = ''.join(result)
        return resultStr

        # hashmap to create freq
        # use maxheap in maxheap sort by freq, char
        # when pop in res extend char freq times until no more heap
        # return res
        #  # time is o of n tp create hashMap
        #  ulogu to make maxHeap
        # ulogu to pop
        # space is o of u for hashmap and o of u for maxheap
        