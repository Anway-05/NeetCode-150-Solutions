class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m=len(num1)
        n=len(num2)
        res=[0]*(m+n)
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                n1=ord(num1[i])-ord('0')
                n2=ord(num2[j])-ord('0')
                prod=n1*n2
                total=prod+res[i+j+1]
                res[i+j+1]=total%10
                res[i+j]+=total//10
        result="".join(map(str,res))
        return result.lstrip('0') if result.lstrip('0') else '0'
        
