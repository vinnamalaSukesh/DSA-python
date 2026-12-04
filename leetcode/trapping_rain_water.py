# def calculate_trapped_rain_water(heights):
#     water = 0
#     for ind, height in enumerate(heights):
#         left_max, right_max = 0, 0
#         for i in range(ind + 1, len(heights)):
#             if heights[i] > right_max: right_max = heights[i]
#         for i in range(ind):
#             if heights[i] > left_max: left_max = heights[i]
#         h = min(left_max, right_max) - height
#         if h > 0: water += h
#     return water
from typing import List

def trap(height: List[int]) -> int:
    n = len(height)
    left_maxms = []
    right_maxms = []
    max_left, max_right = 0, 0

    for i in range(n):
        print(left_maxms)
        print(right_maxms[::-1])
        left_maxms.append(max_left)
        right_maxms.append(max_right)

        if(height[i] > max_left): 
            max_left = height[i]
        if(height[-i - 1] > max_right):
            max_right = height[-i-1]
    water = 0
    for i in range(n):
        water += max(min(left_maxms[i], right_maxms[-i - 1]) - height[i], 0)
    return water

print(trap([4, 2, 3, 4, 3]))