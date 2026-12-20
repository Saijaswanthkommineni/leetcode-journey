import operator
class Solution:
 def subArrayRanges(self,a:list[int])->int:
  p,q=self.f(a,operator.lt)
  r,s=self.f(a,operator.gt)
  return sum(x*((i-p[i])*(q[i]-i)-(i-r[i])*(s[i]-i)) for i,x in enumerate(a))
 def f(self,a,op):
  n=len(a);p=[-1]*n;q=[n]*n;st=[]
  for i,x in enumerate(a):
   while st and op(a[st[-1]],x):q[st.pop()]=i
   if st:p[i]=st[-1]
   st.append(i)
  return p,q