from math import inf
class Solution:
 def maximumSaleItems(self,a,b):
  d=[0]*(b+1);m=inf
  for f,p in a:
   m=min(m,p);v=sum(x%f<1 for x,_ in a)
   for j in range(b,p-1,-1):d[j]=max(d[j],d[j-p]+v)
  return max(v+(b-i)//m for i,v in enumerate(d))