class Solution:
    def reverse(self, x: int) -> int:
        temp=abs(x)
        res=0
        while temp>0:
            if res>(2**31-1)//10:
                return 0
            if res==(2**31-1)//10 and temp%10>7:
                return 0
            res=res*10+temp%10
            temp//=10
        if x<0:
            return -res
        else:
            return res