class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        for num in nums:
            counts[num] = 1 + counts.get(num, 0)
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in counts.items():
            buckets[freq].append(num)
        
        res = []

        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                res.append(num)

        return res[:k]
