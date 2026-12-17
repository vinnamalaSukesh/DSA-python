def threeSumClosest(nums, target):
    nums.sort()
    closest_sum = nums[0] + nums[1] + nums[2]
    print(closest_sum)
    for i in range(len(nums) - 2):
        left, right = i + 1, len(nums) - 1
        while left < right:
            _sum = nums[i] + nums[left] + nums[right]
            print(f"closest_sum={closest_sum}, sum={_sum} i={nums[i]}, left={nums[left]} right={nums[right]}")
            if _sum == target: return _sum
            if abs(target - closest_sum) > abs(target - _sum): closest_sum = _sum
            elif _sum > target:
                right -= 1
            else:
                left += 1
    return closest_sum

print(threeSumClosest([-84,92,26,19,-7,9,42,-51,8,30,-100,-13,-38], 78))