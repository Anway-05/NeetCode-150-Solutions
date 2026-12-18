class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_instance={}
        for idx,ch in enumerate(s):
            last_instance[ch]=idx
        start=0
        end=0
        res=[]
        for i in range(len(s)):
            end=max(end,last_instance[s[i]])
            if i==end:
                res.append(end-start+1)
                start=end+1
                end=start
        return res


        