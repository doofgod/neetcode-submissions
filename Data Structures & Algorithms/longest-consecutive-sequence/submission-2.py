class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        set_nums = set(nums)
        global_max = 0
        
        for val in set_nums:
            curr_max = 1
            
            if val-1 not in set_nums:

                while val + curr_max in set_nums:
                    curr_max += 1

                global_max = max(curr_max, global_max)


        return global_max
            

            