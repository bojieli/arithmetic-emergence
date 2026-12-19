"""Axial reflection/rotation characters. Neutral axial waves carry no phases in X and Y."""
from ranks import *
def mul(A,B):return mm(A,B)
def power(A,n):
 out=axes(len(A))
 for _ in range(n):out=mul(out,A)
 return out
def action(R,S):
 out=[]
 for j in [0,1]:
  for i in range(4):
   out.append(mul(power(R,i),power(S,j)))
 return out
def rep(g):
 characters=[sum(m[i][i] for i in range(len(m))) for m in g]
 char={}
 for name,r,s in [('A1',1,1),('A2',1,-1),('B1',-1,1),('B2',-1,-1)]:
  char[name]=[r**i*s**j for j in [0,1] for i in range(4)]
 char['E']=[2,0,-2,0,0,0,0,0]
 assert all(dot(x,characters)%8==0 for x in char.values())
 copies={k:dot(x,characters)//8 for k,x in char.items()}
 assert sum(v*(1+(name=='E')) for name,v in copies.items())==len(g[0])
 return copies
def sym(g):
 return [tr([vec(congruent(A,X)) for X in basis(len(A))]) for A in g]
def duplicate(g):
 k=len(g[0])
 return [[[A[i%k][j%k] if i//k==j//k else 0 for i in range(2*k)] for j in range(2*k)] for A in g]
def count():
 R=[[0,-1,0],[1,0,0],[0,0,1]]
 S=diag([-1,1,1])
 spatial=action(R,S)
 space_time=[]
 for A in spatial:
  M=embed(A)
  M[0][0]=1
  space_time.append(M)
 primitive=action([[0,1,0],[1,0,0],[0,0,1]],axes(3))
 # On a face at zero in-plane wave number a quarter turn or X reflection
 # exchanges the two diagonal chord families.
 cross=action([[0,1],[1,0]],[[0,1],[1,0]])
 single=action([[1]],[[1]])
 groups=dict(scalar=single,coordinates=space_time,spatial=sym(spatial),
   spacetime=sym(space_time),strain_gauge=spatial,interval_gauge=space_time,
   unit=primitive,unit_fifth=duplicate(primitive),xy_lengths=cross)
 rows={label:rep(g) for label,g in groups.items()}
 for k,gauge in [('spatial','strain_gauge'),('spacetime','interval_gauge')]:
  rows[k+'_quotient']={j:u-rows[gauge][j] for j,u in rows[k].items()}
 assert rows['unit_fifth']['B2']==0 and rows['xy_lengths']['B2']==1
 return rows
def projection():
 # Project coordinate-shift inputs and TT patterns. Count linear equivariant channels.
 rows=[]
 for n in range(2,10):
  # At fixed nonzero spatial direction, test pure gauge transversality.
  k=[n,2*n+1,3*n+2]
  unit=[x/hypot(*k) for x in k]
  projection=lin(1,axes(3),-1,outer(unit,unit))
  witness=max(norm(congruent(projection,g)) for g in gauge(unit))
  rows.append(witness)
 assert rank([vec(v) for n in axes(3) for v in gauge(n)])==6
 return rows
def main():
 out=count()
 for k,v in out.items():print(k,v)
 residuals=projection()
 print('pure TT max',max(residuals))
 Path('little.json').write_text(json.dumps(dict(copies=out,pure=residuals),indent=1)+'\n')
if __name__=='__main__':main()
