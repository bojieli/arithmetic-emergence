import math,json
def profile(n):
 # Positive symmetric transverse wave with peak 1 and Lg/g + .2 log(g) = c.
 h=n//2; g=[-.05*(i*.2)**2/1.01 for i in range(h+1)];c=-.1
 for it in range(60):
  mat=[]
  for i in range(h+1):
   row=[0.]*(h+2)
   row[0]=-1
   if i:row[i]+=.2
   val=.2*g[i]-c
   for j,w in [(-5,1),(5,1),(-1,.25),(1,.25)]:
    k=(i+j)%n;k=min(k,n-k)
    t=math.exp(g[k]-g[i])
    val+=w*(t-1)
    if k:row[k]+=w*t
    if i:row[i]-=w*t
   row[-1]=-val
   mat.append(row)
  err=max(abs(a[-1]) for a in mat)
  if err<2e-12:break
  for i in range(h+1):
   p=max(range(i,h+1),key=lambda k:abs(mat[k][i]))
   mat[p],mat[i]=mat[i],mat[p]
   for j in range(i+1,h+1):
    if mat[j][i]:
     t=mat[j][i]/mat[i][i]
     for k in range(i,h+2):mat[j][k]-=t*mat[i][k]
  d=[0.]*(h+1)
  for j in range(h,-1,-1):
   d[j]=(mat[j][-1]-sum(mat[j][k]*d[k] for k in range(j+1,h+1)))/mat[j][j]
  c+=d[0]
  for i in range(1,h+1):g[i]+=d[i]
 assert g[0]==0 and max(g)==0 and err<2e-12
 print(n,it,c,err,g[-1])
 return dict(n=n,c=c,log=[g[min(i,n-i)] for i in range(n)],residual=err)
if __name__=='__main__':
 a=[profile(n) for n in (500,150)]
 with open('profiles.json','w') as f:print(json.dumps(a,indent=2),file=f)
 with open('profiles.txt','w') as f:
  for p in a: print(p['c'],*p['log'],file=f)
