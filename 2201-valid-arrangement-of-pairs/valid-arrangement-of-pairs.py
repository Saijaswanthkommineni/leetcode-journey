class Solution:
 def validArrangement(self,p):
  g,o,i={}, {}, {}
  for a,b in p:
   g.setdefault(a,[]).append(b)
   o[a]=o.get(a,0)+1
   i[b]=i.get(b,0)+1
  s=next((x for x in g if o[x]-i.get(x,0)==1),p[0][0])
  r=[]
  def f(u):
   while g.get(u)and g[u]:
    v=g[u].pop()
    f(v)
    r.append([u,v])
  f(s)
  return r[::-1]