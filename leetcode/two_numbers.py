def twoSum(nums, target):
        hashset = dict()
        for i in range(len(nums)):
            print(hashset)
            if target - nums[i] in hashset:
                return [i, hashset[target - nums[i]]]
            hashset[nums[i]] = i

print(twoSum([2,7,11,15], 9))