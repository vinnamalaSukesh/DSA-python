def product_of_array(nums):
    prefixes = [1]
    results = [1] * len(nums)
    for i in range(1, len(nums)):
        prefixes.append(nums[i - 1] * prefixes[-1])
    suffix = 1
    
    for i in range(len(nums) - 1, -1, -1):
        results[i] = suffix * prefixes[i]
        suffix *= nums[i]
    return results

print(product_of_array([1, 2, 3, 4]))

