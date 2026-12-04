def merge_intervals(intervals):
    intervals.sort()
    idx = 0
    for i in range(1, len(intervals)):
        if intervals[idx][1] >= intervals[i][0]:
            intervals[idx][1] = max(intervals[idx][1], intervals[i][1])
        else:
            idx += 1
            intervals[idx] = intervals[i]
    return intervals[:idx + 1]

print(merge_intervals([[1, 3], [4, 8], [5, 6]]))