from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.points=defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.points[(point[0],point[1])]+=1

    def count(self, point: List[int]) -> int:
        cnt=0
        x,y=point
        for x2,y2 in self.points:
            if y==y2:
                if x==x2:
                    continue
                d=x-x2
                if ((x,y+d) in self.points and (x2,y2+d) in self.points):
                    cnt+=(1*self.points[(x,y+d)]*self.points[(x2,y2+d)]*self.points[(x2,y)])
                if ((x,y-d) in self.points and (x2,y2-d) in self.points):
                    cnt+=(1*self.points[(x,y-d)]*self.points[(x2,y2-d)]*self.points[(x2,y)])
            else:
                continue
        return cnt
