class Solution:
 def countPyramids(self,g):
  m,n=len(g),len(g[0])
  if n<3 or m<2:return 0
  def f(a):
   p=[0]*(n+2);r=0
   for v in a[::-1]:
    c=[x and min(p[i],p[i+1],p[i+2])+1 for i,x in enumerate(v)]
    r+=sum(c)-sum(v)
    p=[0]+c+[0]
   return r
  return f(g)+f(g[::-1])