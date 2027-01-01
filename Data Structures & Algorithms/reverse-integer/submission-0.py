class Solution:
    def reverse(self, x: int) -> int:
        temp=abs(x)
        res=0
        while temp>0:
            res=res*10+temp%10
            temp//=10
        if res>2**31-1:
            return 0
        else:
            if x<0:
                return -res
            else:
                return res