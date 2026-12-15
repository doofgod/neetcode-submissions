class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import heapq 
        from collections import defaultdict 
        
        counter = defaultdict(int)
        for val in nums:
            counter[val] += 1
        
        counter_list = []

        for value, count in counter.items():
            counter_list.append((count * -1, value))
        
        heapq.heapify(counter_list)

        ret = []
        for i in range (k):
            val = heapq.heappop(counter_list)
            ret.append(val[1])

        return ret 