'''
DP
maxNonOverlappingFromIdx(idx)
options at each idx:
- skip this interval: R(idx + 1)
- take this interval: 1 + R(idx after overlapping)
base case: idx >= len(intervals) -> 0

Complexity Analysis:
If we memoize each recursive call, we have at most n calls
Work at each call:
Loops throuhg intervals to determine which ones we skip:
- we could end up looping through these many times:
- imagine 5 intervals that all overlap

R(0): take case -> loops through all others determining we should ski them
R(1): take case -> loops through 1...5 to determine if we shoudl skip them

=> O(n^2)
We can reduce this by precomputing overlaps

'''

from functools import cache
from bisect import bisect_left
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        @cache
        def maxNonOverlappingFromIdx(idx):
            if idx >= len(intervals):
                return 0
            
            interval = intervals[idx]

            # take
            # first interval with i.start >= interval.end
            firstNonOverlapping = bisect_left(interval_starts, interval[1])
            # print(idx, firstNonOverlapping)
            
            # so we want to skip intervals idx:firstNonOverlapping
            takeCount = 1 + maxNonOverlappingFromIdx(firstNonOverlapping)

            # skip
            skipCount = maxNonOverlappingFromIdx(idx + 1)

            return max(takeCount, skipCount)

        intervals = sorted(intervals, key=lambda x: x[0])
        interval_starts = [interval[0] for interval in intervals]
        return len(intervals) - maxNonOverlappingFromIdx(0)


           




        