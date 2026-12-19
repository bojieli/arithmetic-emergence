import math,cmath,json,sys
from pathlib import Path
def load(name,key):
 d={}
 for row in Path(name).read_text().splitlines():
  a=row.split();index=tuple(map(int,a[:key]))
  assert index not in d
  d[index]=list(map(float,a[key:]))
 return d
pred=load('forecast.txt',5);raw=load('raw.txt',6)
def wrap(x):return math.remainder(x,math.tau)
def data():
 out=[]
 for (kind,r,n,M,sgn,j),(x,y,loss,opp,drift)in raw.items():
  z=complex(x,y)
  if (kind,-r,n,M,sgn,j) not in raw or (kind,r,n,M,-sgn,j) not in raw:continue
  rev=complex(*raw[kind,r,n,M,-sgn,j][:2]);neg=complex(*raw[kind,-r,n,M,sgn,j][:2])
  b,_,_,gap,ad,_=pred[kind,r,n,16384,j]
  dyn=pred[kind,r,n,min(M,16384),j][2]*M
  phi=sgn*b
  p=cmath.phase(z)
  direct=wrap(p+dyn)
  ratio=cmath.phase(z*rev.conjugate())
  out.append(dict(kind=kind,r=r,n=n,M=M,B=M/(n*n),sgn=sgn,j=j,pred=phi,drift=drift,loss=loss,opp=opp,ret=abs(z)**2,
   actual=direct,phase=abs(wrap(direct-phi)),ratio_actual=ratio,ratio=abs(wrap(ratio-2*phi)),
   paired=abs(wrap(cmath.phase(z*neg.conjugate())-2*phi)),wrong=abs(wrap(direct+phi)),
   gap=gap,ad=ad*16384/M,raw=p))
 return out
def report(z):
 def stats(rows):
  return [max(row[k]for row in rows) for k in ['phase','ratio','paired','loss','opp','ad']]+[min(row['ret']for row in rows)]
 def show(key,rows):
  if rows:print(key,len(rows),*('%.7g'%x for x in stats(rows)))
 print('cases | max dynamic-subtracted | reverse ratio | charge ratio | positive leakage | negative leakage | interband scale | min same-mode action')
 active=[s for s in z if s['kind']==0]
 for B in (128,512,2048,8192,32768):
  show('B'+str(B),[s for s in active if s['B']==B])
 for n in (1,2,4,8):
  show('fixed'+str(n),[s for s in active if s['M']==8192 and s['n']==n])
  show('slow'+str(n),[s for s in active if s['B']==32768 and s['n']==n])
 for r in [1,2]:
  for j in range(5):
   show('r%db%d'%(r,j),[s for s in active if s['r']==r and s['j']==j and s['B']==32768])
 for kind in (1,2):show('ctl'+str(kind),[s for s in z if s['kind']==kind])
 print('spectral residual',max(p[-1]for p in pred.values()),'gauge',max(p[1]for p in pred.values()))
 print('fine graph angular diff',max(abs(wrap(p[0]-pred[k,r,n,8192,j][0]))for (k,r,n,M,j),p in pred.items()if M==16384))
 print('max average angle quadrature diff x longest M',max(abs(p[2]-pred[k,r,n,8192,j][2])*32768*n*n for (k,r,n,M,j),p in pred.items()if M==16384 and k in(0,2)))
 print('action residual',max(abs(s['drift'])for s in z))
 print('slow worst',max((s['phase'],s['r'],s['n'],s['j'])for s in active if s['B']==32768))
if __name__=='__main__':
 rows=data()
 report(rows)
 if len(sys.argv)==1:
  assert len(rows)==len(raw)
  Path('results.json').write_text(json.dumps(rows,indent=1)+'\n')
