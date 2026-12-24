"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""


'''
think in terms of tracks:
iterate through intervals:
- tracks to begin with = 1: ending at -inf
- then at each new interval, check if its >= any existing track end - then the new track end becomes the new intervals end
- otherwise create a new track with that interval end

Complexity analysis:
- at each step we need to check all track endpoints:
- in the worst case we could have n tracks
=> O(n^2)


intervals=[(0,50),(10,60),(60,110),(70,120),(20,70),(30,80),(40,90),(50,100),(80,130),(90,140),(100,150)]

With a heap:
we're sorted by interval start
so we know, the earlier intervals we encounter need the earlier ending meeting rooms. => min heap


(1,5),(2,6),(3,7),(4,8),(5,9)

5

'''

from heapq import heappush, heappop

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0

        intervals = sorted(intervals, key = lambda x: x.start)
        ends = [float('-inf')] # min heap
        max_rooms = 0
        for interval in intervals:
            # if the best room doesn't work, then no room will work
            best_room_end = heappop(ends)
            if best_room_end <= interval.start:
                heappush(ends, interval.end)
            else:
                heappush(ends, interval.end)
                heappush(ends, best_room_end)
                
            max_rooms = max(max_rooms, len(ends))

        return max_rooms

        