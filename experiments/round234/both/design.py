from dual_rank import *
from choose import sets,choose
def rank(A,p):
 x=0
 A=[q[:] for q in A]
 for j in range(len(A[0])):
  h=next((i for i in range(x,len(A)) if A[i][j]%p),None)
  if h==None:continue
  A[x],A[h]=A[h],A[x]
  z=pow(A[x][j],-1,p)
  for i in range(x+1,len(A)):
   b=A[i][j]*z%p
   A[i]=[(r-b*t)%p for r,t in zip(A[i],A[x])]
  x+=1
  if x==len(A):break
 return x
def layouts(d,Q):
 for tag in ('drift','both'):
  for channels in ('sum','pair'):
   yield tag+'_'+channels,sets(d)[tag],Q if channels=='pair' else Q[:20*d]+[Q[-1]]
if __name__=='__main__':
 out={};ranks={}
 for d in (1,2,3):
  seq=roots(520*d)
  ranks[d]=[]
  for _ in range(2):
   p,z=next(seq)
   q=system(d,p,z)
   r={tag:[rank(m[:-1],p),rank(m,p)] for tag,_,m in layouts(d,q) if tag.startswith('both')}
   print(d,p,r,flush=True)
   ranks[d].append(dict(p=p,z=z,ranks=r))
  Q=system(d)
  out[d]={tag:choose(M,c) for tag,c,M in layouts(d,Q)}
 Path('selected.json').write_text(json.dumps(out,indent=1))
 Path('ranks.json').write_text(json.dumps(ranks,indent=1))
