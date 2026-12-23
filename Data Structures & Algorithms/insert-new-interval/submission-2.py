'''
Intuition:
- we're only going to have to merge a small number of intervals
    - only the ones newInterval intersects with

Idea:
1. find the insertion location for interval: the idx where newInterval.start < interval[idx].start
2. walk forward until we find an interval with interval.start > newInterval.end  -> end_idx
3. merge all intervals between idx and end_idx
 - we need to be careful about handling the end of the newInterval - when we merge, the last merged interval could have an end > newInterval.end - and we must make newInterval.end = max(newInterval.end, lastInterval.end)

Implementation:
- we can binary search for an interval with: newInterval.start < interval[idx].start
- we can binary search for the end_idx

Complexity Analysis:
=> O(log n) for the searches
=> O(n)

'''


from bisect import bisect_left, bisect_right

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if len(intervals) == 0:
            return [newInterval]
        # finds the first interval st. interval.end >=  newInterval.start
        start_idx = bisect_left(intervals, newInterval[0], key = lambda interval: interval[1])
        # first interval st. interval.start > newInterval.end
        end_idx = bisect_right(intervals, newInterval[1], key = lambda interval: interval[0])
        print(start_idx, end_idx)
        newInterval[1] = max(newInterval[1], intervals[end_idx - 1][1] if end_idx - 1 >= 0 else float('-inf'))
        newInterval[0] = min(newInterval[0], intervals[start_idx][0] if start_idx <len(intervals) else float('inf'))
        # merge all intervals: start_idx:end_idx
        intervals = intervals[:start_idx] + [newInterval] + intervals[end_idx:]

        return intervals


        