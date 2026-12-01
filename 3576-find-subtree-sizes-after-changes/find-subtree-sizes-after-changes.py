from collections import defaultdict
class Solution:
 def findSubtreeSizes(self,p,s):
  n=len(s);g=[[]for _ in range(n)]
  for i in range(1,n):g[p[i]].append(i)
  d=defaultdict(list);a=[0]*n
  def f(u,pa):
   a[u]=1;d[s[u]].append(u)
   for v in g[u]:f(v,u)
   t=d[s[u]][-2]if len(d[s[u]])>1 else pa
   if t!=-1:a[t]+=a[u]
   d[s[u]].pop()
  f(0,-1)
  return a