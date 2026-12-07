from typing import List

def removeDuplicates(nums: List[int]) -> int:
    wtr_ptr, rd_ptr = 0, 1
    while rd_ptr < len(nums) and wtr_ptr < len(nums):
        if nums[wtr_ptr] != nums[rd_ptr]:
            wtr_ptr += 1
            nums[wtr_ptr] = nums[rd_ptr]
        rd_ptr += 1
    return nums[:wtr_ptr + 1]

print(removeDuplicates([0,0,1,1,1,2,2,3,3,4]))