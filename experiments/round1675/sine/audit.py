from fractions import Fraction as Q
from pathlib import Path
import json
def check(r):
 rows=r['cert'];n=2*r['degree']
 assert all(j-i>=2400 and 0<=i<j<=35984 for _,(i,j),*_ in rows)
 w=[Q(t[2]) for t in rows]
 basis=[i for i,t in enumerate(rows) if t[5]]
 assert len(basis)==n
 X=[list(map(Q,t[4])) for t in rows]
 mat=[[X[i][j] for i in basis]+[-sum(v*x[j] for v,x in zip(w,X))] for j in range(n)]
 for k in range(n):
  m=next(i for i in range(k,n) if mat[i][k])
  mat[k],mat[m]=mat[m],mat[k]
  mat[k]=[x/mat[k][k] for x in mat[k]]
  for i in range(n):
   if i!=k and mat[i][k]:mat[i]=[a-mat[i][k]*b for a,b in zip(mat[i],mat[k])]
 for i,row in zip(basis,mat):w[i]+=row[-1]
 assert all(sum(v*x[j] for v,x in zip(w,X))==0 for j in range(n))
 bound=abs(sum(v*Q(t[3]) for v,t in zip(w,rows)))/sum(map(abs,w))
 assert abs(float(bound)-r['lower'])<1e-5 and bound<=Q(r['upper'])
 return bound
if __name__=='__main__':
 for f in sorted(Path('results').glob('*/*/*.out')):
  print(f.stem,[round(float(check(r)),5) for r in json.loads(f.read_text())])
