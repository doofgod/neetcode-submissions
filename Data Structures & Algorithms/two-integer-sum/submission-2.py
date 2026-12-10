class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_needed = []
        for key, value in enumerate(nums):

            if value in diff_needed:
                return [diff_needed.index(value), key]
            diff_needed.append(target-value)

        