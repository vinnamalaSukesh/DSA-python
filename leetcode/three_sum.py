def threeSum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    n = len(nums)
    triplets = []
    for i in range(n - 2):
        if i != 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, n -1
        while left < right:
            _sum = nums[i] + nums[left] + nums[right]
            if _sum > 0:
                right -= 1
            elif _sum < 0:
                left += 1
            else:
                triplets.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                right -= 1
                left += 1
    return triplets

print(threeSum([-100,-70,-60,110,120,130,160]))