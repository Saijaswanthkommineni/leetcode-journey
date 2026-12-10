class Solution:
 def arrayChange(self,a,o):
  d={x:i for i,x in enumerate(a)}
  for x,y in o:
   i=d.pop(x)
   a[i]=y
   d[y]=i
  return a