class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res=[]
        intervalinhand=intervals[0]
        i=1
        while i<len(intervals):
            if intervalinhand[1]>=intervals[i][0]:
                intervalinhand=[min(intervalinhand[0],intervals[i][0]),
                max(intervalinhand[1],intervals[i][1])]
            else:
                res.append(intervalinhand)
                intervalinhand=intervals[i]
            i+=1
        res.append(intervalinhand)
        return res
