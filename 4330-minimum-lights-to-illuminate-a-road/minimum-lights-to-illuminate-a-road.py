class Solution:
 def minLights(self,a:list[int])->int:
  n=len(a);d=[0]*(n+1)
  for i,v in enumerate(a):
   if v:
    d[max(0,i-v)]+=1
    d[min(n,i+v+1)]-=1
  c=0
  for i in range(n):
   c+=d[i];d[i]=c
  ans=i=0
  while i<n:
   if not d[i]:ans+=1;i+=3
   else:i+=1
  return ans