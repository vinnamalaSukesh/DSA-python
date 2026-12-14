def sub_array_sum_equals_to_k(nums, k):
    hash, count, _sum = {}, 0, 0
    for i in range(len(nums)):
        _sum += nums[i]
        if _sum == k:
            count += 1
        count += hash.get(_sum - k, 0) 
        hash[_sum] = hash.get(_sum, 0) + 1
    return count

print(sub_array_sum_equals_to_k([1,2,3], 3))