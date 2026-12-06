from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        fullC = Counter(nums)
        unique = sorted(fullC.keys(), key=lambda x: fullC[x], reverse=True)
        return unique[:k]
