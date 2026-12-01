from math import gcd
class Solution:
 def nthUglyNumber(self,n,a,b,c):
  l=lambda x,y:x*y//gcd(x,y)
  ab=l(a,b);bc=l(b,c);ac=l(a,c);abc=l(ab,c)
  s,e=1,2*10**9
  while s<e:
   m=(s+e)//2
   if m//a+m//b+m//c-m//ab-m//bc-m//ac+m//abc>=n:e=m
   else:s=m+1
  return s