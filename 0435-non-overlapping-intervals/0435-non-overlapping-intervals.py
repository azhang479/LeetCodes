class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        #if only touch, then non overlapping 
        intervals.sort()
        if len(intervals) == 0:
            return 0
        
        #sort the intervals, then for each interval that overlaps, we greedily pick the one with the earlier end time to keep as it must encompass the same or lesser slots
        currStart = intervals[0][0]
        currEnd = intervals[0][1]
        removed = 0
        for interval in intervals[1:]:
            #if overlapping (start is before end)
            if interval[0] < currEnd:
                removed += 1
                #keep the one with the earlier end (this is if current end is later)
                if interval[1] <= currEnd:
                    currStart = interval[0]
                    currEnd = interval[1]
            else:
                currEnd = interval[1]
        return removed










