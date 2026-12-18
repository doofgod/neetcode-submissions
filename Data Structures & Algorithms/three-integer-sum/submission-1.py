class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)

        res = []

        for i in range(len(sorted_nums)):
            if i> 0 and sorted_nums[i-1] == sorted_nums[i]:
                continue

            a = sorted_nums[i]

            l = i + 1
            r = len(sorted_nums) - 1

            while l < r:
                temp = a + sorted_nums[l] + sorted_nums[r]
                if temp == 0:
                    res.append([a, sorted_nums[l], sorted_nums[r]])  
                    l += 1 
                    r -= 1
                    while l < r and sorted_nums[l] == sorted_nums[l - 1]:
                        l += 1
                    while l < r and sorted_nums[r] == sorted_nums[r + 1]:
                        r -= 1
                elif temp < 0:
                    l += 1
                elif temp > 0:
                    r -= 1 
                
        return res