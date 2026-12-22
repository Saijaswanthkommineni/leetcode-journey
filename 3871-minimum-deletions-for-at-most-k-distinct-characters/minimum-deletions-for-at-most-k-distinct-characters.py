from collections import Counter
class Solution:
 def minDeletion(self,s:str,k:int)->int:
  a=sorted(Counter(s).values())
  return sum(a[:max(0,len(a)-k)])