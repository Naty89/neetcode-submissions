class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        final = []

        for i in range(len(nums)):
            right = len(nums) - 1
            left = i + 1
        
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    triple = sorted([nums[i], nums[left],nums[right]])
                    if triple not in final:
                        final.append(triple)
                    left += 1
                    right -= 1
        
        return final

        