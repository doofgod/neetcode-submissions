class Solution:
    def trap(self, height: List[int]) -> int:
        ret = 0
        stack = []

        for index, value in enumerate(height):
            while stack and height[stack[-1]] < value:
                bottom = stack.pop()

                if not stack:
                    break

                left = stack[-1]
                width = index - left - 1
                internal_height = min(value, height[left]) - height[bottom]
                ret += width * internal_height

            stack.append(index)

        return ret