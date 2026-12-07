def container_with_most_water(height):
    max_capacity, capacity, left, right = 0, 0, 0, len(height) - 1
    while left < right:
        if height[left] >= height[right]:
            capacity = height[right] * (right - left)
            right -= 1
        else:
            capacity = height[left] * (right - left)
            left += 1
        if capacity > max_capacity:
            max_capacity = capacity
    return max_capacity
        
print(container_with_most_water([1,8,6,2,5,4,8,3,7]))