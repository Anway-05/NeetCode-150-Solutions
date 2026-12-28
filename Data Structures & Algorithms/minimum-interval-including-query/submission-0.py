import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        sorted_queries=sorted(enumerate(queries),key=lambda x:x[1])
        intervals.sort()
        heap=[]
        res=[-1]*len(queries)
        i=0
        for idx,query in sorted_queries:
            while i<len(intervals) and query>=intervals[i][0]:
                heapq.heappush(heap,(intervals[i][1]-intervals[i][0]+1,intervals[i][1]))
                i+=1
            while heap and heap[0][1]<query:
                heapq.heappop(heap)
            if heap:
                res[idx]=heap[0][0]
            else:
                res[idx]=-1
        return res


        
        