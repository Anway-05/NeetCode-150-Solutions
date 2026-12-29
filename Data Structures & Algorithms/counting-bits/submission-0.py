class Solution:
    def countBits(self, n: int) -> List[int]:
        res=[-1]*(n+1)
        for i in range(n+1):
            count=0
            num=i
            if num<=1:
                res[i]=num
            else:
                while num>0:
                    num=num & (num-1)
                    count+=1
                res[i]=count
        return res