class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # minHeap = []

        # for n in nums:
        #     heapq.heappush(minHeap, n)
        #     if len(minHeap) > k:
        #         heapq.heappop(minHeap)

        # return minHeap[0]

        heap = [-n for n in nums]

        heapq.heapify(heap)

        for i in range(k - 1):
            heapq.heappop(heap)

        return -heap[0]




        