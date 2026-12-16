class Solution:
 def findFarmland(self,a):
  m,n=len(a),len(a[0]);r=[]
  for i in range(m):
   for j in range(n):
    if not a[i][j]or i and a[i-1][j]or j and a[i][j-1]:continue
    x,y=i,j
    while x+1<m and a[x+1][j]:x+=1
    while y+1<n and a[x][y+1]:y+=1
    r.append([i,j,x,y])
  return r