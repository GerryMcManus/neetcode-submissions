class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(list)
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        
        buckets = [[] for a in range(len(nums) + 1)]

        for n, num in freq.items():
            buckets[num].append(n)

        result = []
        for num in range(len(buckets)-1, 0, -1):
            for n in buckets[num]:
                result.append(n)
                if (len(result) == k):
                    return result
        return result