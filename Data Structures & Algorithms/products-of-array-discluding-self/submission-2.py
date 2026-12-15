class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums_product_except_self = [1] * len(nums)
        rev_nums_product_except_self = [1] * len(nums)


        for i in range (1,len(nums)):
            nums_product_except_self[i] = nums[i -1] * nums_product_except_self[i-1]

        for i in range (len(nums) - 2, -1, -1):
            rev_nums_product_except_self[i] = nums[i + 1] * rev_nums_product_except_self[i+1]

        return [nums_product_except_self[i] * rev_nums_product_except_self[i] for i in  range(0, len(nums))]
        