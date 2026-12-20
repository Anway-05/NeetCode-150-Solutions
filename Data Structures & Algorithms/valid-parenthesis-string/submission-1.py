class Solution:
    def checkValidString(self, s: str) -> bool:
        high=low=0
        for ch in s:
            if ch=='(':
                high+=1
                low+=1
            elif ch==')':
                high-=1
                low-=1
            else:
                low=low-1
                high+=1
            if high<0:
                return False
            low=max(0,low)
        return low==0
        