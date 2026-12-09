from collections import defaultdict
class Solution:
 def matchReplacement(self,s:str,t:str,m):
  d=defaultdict(set)
  for a,b in m:d[a].add(b)
  n=len(t)
  for i in range(len(s)-n+1):
   if all(x==y or x in d[y] for x,y in zip(s[i:i+n],t)):return True
  return False