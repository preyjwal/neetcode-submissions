class Solution:
    def trap(self, height: List[int]) -> int:
        length = len(height)
        total = 0
        l, r = 0, length - 1
        l_max = height[0]
        r_max = height[length - 1]
        while l < r:
            left, right = height[l], height[r]
            if left <= right:
                if left > l_max:
                    l_max = left
                else:
                    total += l_max - left
                    l += 1
            if right < left:
                if right > r_max:
                    r_max = right
                else:
                    total += r_max - right
                    r -= 1
        return total

            
            


