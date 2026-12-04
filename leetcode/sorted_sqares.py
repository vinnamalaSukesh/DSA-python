from typing import List

# def sortedSquares(nums: List[int]) -> List[int]:
#     n = len(nums)
#     sqrs = [0] * n 
#     left, right = 0, n - 1
#     n -= 1
    
#     while left < right:
#         left_sq = nums[left] * nums[left]
#         right_sq = nums[right] * nums[right]
        
#         if left_sq == right_sq:
#             sqrs[n] = right_sq
#             sqrs[n - 1] = left_sq
#             left += 1
#             right -= 1
#             n -= 2
#         elif left_sq > right_sq:
#             sqrs[n] = left_sq
#             left += 1
#             n -= 1
#         else:
#             sqrs[n] = right_sq
#             right -= 1
#             n -= 1
    
#     return sqrs

def sortedSquares(nums):
    #in place sorting
    n = len(nums)
    for i in range(n):
        nums[i] = nums[i] * nums[i]
    i, j = 0, n - 1
    while i < j:
        print(f"i={i} j={j} nums={nums}")
        if nums[i] > nums[j]:
            nums[i], nums[j], nums[j - 1] = nums[j - 1], nums[i], nums[j]
        else:
            nums[i], nums[j - 1] = nums[j - 1], nums[i]
        j -= 1
    return nums

print(sortedSquares([-1, -2, -3, 0, 1, 2, 3]))