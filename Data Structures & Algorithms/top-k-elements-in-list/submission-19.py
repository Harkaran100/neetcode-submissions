class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        for num in nums:
            if num not in hashMap:
                hashMap[num] = 0
            hashMap[num] += 1
        minHeap = []
        for number in hashMap:
            count = hashMap[number]
            heapq.heappush(minHeap,(count,number))

            if len(minHeap) > k:
                heapq.heappop(minHeap)
        res = []
        while minHeap:
            pair = heapq.heappop(minHeap)
            res.append(pair[1])
        return res

            
       # input is array nums and integer k, return k most frequent elements
       # firstly need to count all elements
       # o of n time and space with hashMap
       # i think heap next whether min or max # 
       #i think we could do both but minHeap is better as will take o of k space rather then o of n as we can maintian it at size k everytime greater then we pop and at end we put all values in a res and return

       # tiem is o of n + o of n for populating minheap
       # each add operation is k log k
       # each pop is also k log k

        # add end we do k x klog k pops
        # so overall it is o of n + o of n x klogk + o of k x klog k time
        # space is o on n for hashMap and o of k for minheap