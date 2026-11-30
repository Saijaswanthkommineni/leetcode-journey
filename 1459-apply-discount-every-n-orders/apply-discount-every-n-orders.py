from typing import List

class Cashier:
 def __init__(self,n:int,d:int,p:List[int],r:List[int]):
  self.c=0;self.n=n;self.d=d;self.m=dict(zip(p,r))
 def getBill(self,p:List[int],a:List[int])->float:
  self.c+=1
  s=sum(self.m[x]*y for x,y in zip(p,a))
  return s*(100-self.d)/100 if self.c%self.n==0 else s