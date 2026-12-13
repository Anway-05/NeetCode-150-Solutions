class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps=[float('inf')]*len(nums)
        jumps[-1]=0
        for i in range(len(nums)-2,-1,-1):
            val=nums[i]
            if i+val>=len(nums)-1:
                jumps[i]=1
            else:
                for idx in range(i+1,i+val+1):
                    jumps[i]=min(jumps[i],jumps[idx])
                jumps[i]+=1
        return jumps[0]                    


