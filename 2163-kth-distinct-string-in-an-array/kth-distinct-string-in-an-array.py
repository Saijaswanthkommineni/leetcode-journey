from collections import Counter
class Solution:
 def kthDistinct(self,a:List[str],k:int)->str:
  d=Counter(a)
  for x in a:
   if d[x]==1:
    k-=1
    if k==0:return x
  return ""