from typing import List

def moveZeroes(nums: List[int]) -> None:
    wtr_ptr, rd_ptr, n = 0, 1, len(nums)
    while wtr_ptr != 0 and wtr_ptr < n:
        wtr_ptr += 1
    rd_ptr = wtr_ptr + 1
    print(rd_ptr, wtr_ptr)
    while rd_ptr < n:
        if nums[rd_ptr] != 0:
            nums[rd_ptr], nums[wtr_ptr] = nums[wtr_ptr], nums[rd_ptr]
            wtr_ptr += 1
        rd_ptr += 1
    return nums

print(moveZeroes([1, 2]))