class Solution:
    def maxArea(self, heights: List[int]) -> int:
        global_max =0
        l, r = 0, len(heights) - 1 
        
        while l < r:
            width = r - l
            area = min(heights[l], heights[r]) * width
            global_max = max(global_max, area)

            if heights[l] <= heights[r]: 
                l += 1
            elif heights[l] > heights[r]: 
                r -= 1

                 

        return global_max