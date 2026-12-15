# def container_with_most_water(height):
#     max_capacity, capacity, left, right = 0, 0, 0, len(height) - 1
#     while left < right:
#         if height[left] >= height[right]:
#             capacity = height[right] * (right - left)
#             right -= 1
#         else:
#             capacity = height[left] * (right - left)
#             left += 1
#         if capacity > max_capacity:
#             max_capacity = capacity
#     return max_capacity
        
def container_with_most_water(height):
    l, r = 0, len(height) - 1
    most_water, water = 0, 0
    while l < r:
        if height[l] <= height[r]:
            water = (r - l) * height[l]
            l += 1
        else:
            water = (r - l) * height[r]
            r -= 1
        if water > most_water:
            most_water = water
    return most_water

print(container_with_most_water([1,1]))