class Solution:
    def canJump(self, nums: List[int]) -> bool:
        possibility=[False]*len(nums)
        possibility[0]=True
        for i in range(len(nums)):
            if possibility[i]:
                if (i+nums[i])<len(nums):
                    for idx in range(i,i+nums[i]+1):
                        possibility[idx]=True
                else:
                    return True
        return possibility[-1]

        