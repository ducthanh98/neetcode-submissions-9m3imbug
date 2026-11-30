class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key= lambda x: (x[0], x[1]))
        if len(intervals) == 0:
            return []

        res = []
        tmp = intervals[0]

        for i in range(1,len(intervals)):
            if tmp[1] >= intervals[i][0]:
                tmp[0] = min(tmp[0], intervals[i][0])
                tmp[1] = max(tmp[1], intervals[i][1])
            else:
                res.append(tmp)
                tmp = intervals[i]
        res.append(tmp)
        return res
