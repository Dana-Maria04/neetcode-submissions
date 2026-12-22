class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # first approach is to store the freq in a hashmap and then sort after the values and 
        # return the first k keys => O(NlogN)

        # we can use a min heap to reduce the time compelxity from O(NlogN) to O(NlogK), where K is 
        # the number of the k freq elements we need to figure out

        # why is NlogK better than NlogN? Well for example for an N exponentially larger even if 
        # K is a tenth of it, we still get a smaller time complexity
        # for example N = 10000 and K = 10

        cnt = Counter(nums) # hashtable with the key = num & value = freq of the num
        min_heap = []

        for num, freq in cnt.items():
            heapq.heappush(min_heap, (freq, num))
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        
        # Maintain a min-heap of size k storing (freq, num) pairs.
        # The smallest frequency stays at the top; when size > k, pop removes it.
        # Example (k=2):
        #   push (1, 'a') -> [(1, 'a')]
        #   push (3, 'b') -> [(1, 'a'), (3, 'b')]
        #   push (2, 'c') -> [(1, 'a'), (3, 'b'), (2, 'c')] -> pop (1, 'a') -> [(2, 'c'), (3, 'b')]

        
        return [num[1] for num in min_heap]
         