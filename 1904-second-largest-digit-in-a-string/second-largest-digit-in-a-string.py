class Solution:
 def secondHighest(self,s:str)->int:
  a=sorted({int(x) for x in s if x.isdigit()})
  return a[-2] if len(a)>1 else -1