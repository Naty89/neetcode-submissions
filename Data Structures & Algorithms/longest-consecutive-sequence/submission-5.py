class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)<1:
            return 0

        final = sorted(set(nums))
        count = 1
        best = 1
        for i in range(len(final)-1):
            if final[i]+1 == final[i+1]:
                count += 1
            else:
                count = 1
            best = max(best, count)


        return best 