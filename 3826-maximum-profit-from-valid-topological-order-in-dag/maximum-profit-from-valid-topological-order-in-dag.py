class Solution:
 def maxProfit(self,n:int,edges:List[List[int]],score:List[int])->int:
  pre=[0]*n
  for u,v in edges:pre[v]|=1<<u
  m=1<<n;dp=[-1]*m;dp[0]=0
  for mask in range(m):
   if dp[mask]<0:continue
   p=mask.bit_count()+1
   for i in range(n):
    b=1<<i
    if mask&b or pre[i]&mask!=pre[i]:continue
    j=mask|b
    dp[j]=max(dp[j],dp[mask]+score[i]*p)
  return dp[-1]