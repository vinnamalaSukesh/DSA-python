def next_permutation(nums):
    n = m = len(nums)
    n -= 1
    while n > 0:
        if nums[n] <= nums[n - 1]:
            n -= 1
        else:
            print(n)
            next_min = n
            i = n + 1
            while i < m:
                if nums[i] < nums[next_min] and nums[i] > nums[n - 1]:
                    next_min = i
                i += 1
            nums[:] = nums[:n - 1] + [nums[next_min]] + sorted([nums[n - 1]] + nums[n:next_min] + nums[next_min + 1:m])
            return nums
    return nums[::-1]
        
print(next_permutation([2,3,1]))