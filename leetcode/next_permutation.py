# def next_permutation(nums):
#     n = m = len(nums)
#     n -= 1
#     while n > 0:
#         if nums[n] <= nums[n - 1]:
#             n -= 1
#         else:
#             next_min = n
#             i = n + 1
#             while i < m:
#                 if nums[i] < nums[next_min] and nums[i] > nums[n - 1]:
#                     next_min = i
#                 i += 1
#             nums[:] = nums[:n - 1] + [nums[next_min]] + sorted([nums[n - 1]] + nums[n:next_min] + nums[next_min + 1:m])
#             break
#     if n == 0: 
#         nums[:] = nums[::-1]
        
def next_permutation(nums):
    n = len(nums) - 1
    while n > 0 and nums[n] <= nums[n - 1]:
        n -= 1
    if n > 0:
        next_high_ind = m = n
        while m < len(nums):
            if nums[n - 1] < nums[m] and nums[m] <= nums[next_high_ind]: next_high_ind = m
            m += 1
        nums[n - 1], nums[next_high_ind] = nums[next_high_ind], nums[n - 1]
    l, r = n, len(nums) - 1
    while l < r:
        nums[l], nums[r] = nums[r], nums[l]
        l += 1
        r -= 1
    return nums

print(next_permutation([2,3,1,3,3]))