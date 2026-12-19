import sys,json,math
from pathlib import Path
r=Path('../../round99/long');p=Path('../../round96/core')
sys.path[:0]=[str(r.resolve()),str(p.resolve())]
from reduce import read,compare,interval,pos,sample
from velocity import gradients
from math import atan2,fsum,remainder
cases=json.loads(Path('cases.json').read_text())
def integrated(A,i,j,k=25,s=26):
 q=A[0][24]
 loss=(A[i][k]-A[j][k])/q
 d=fsum(x[s] for x in A[i+1:j+1])/q
 return dict(loss=loss,source=d,net=loss+d,share=-d/loss if abs(loss)>1e-9 else None)
def periodic(i):
 c=cases[i];L=.2*c['n'];a=[];b=[];g=[];mom=[]
 for l in Path(f'packet{i}.txt').read_text().splitlines():
  v=l.split()
  if v[0] in ('profile','corr','slices'):continue
  if v[0]=='bands':
   assert int(v[1])==8*len(b)
   b.append(list(map(float,v[2:])))
  elif v[0]=='momentum':
   assert int(v[1])==8*len(mom)
   mom.append(list(map(float,v[2:])))
  elif v[0]=='gradient':
   assert int(v[1])==8*len(g)
   g.append(list(map(float,v[2:])))
  else:
   assert int(v[1])==8*len(a)
   a.append(list(map(float,v)))
 assert len(a)==len(b)==len(g)==len(mom)==1809
 assert all(len(x)==11 and all(map(math.isfinite,x)) for x in b)
 assert all(len(x)==30 and all(map(math.isfinite,x)) for x in a)
 A0=a[0][16];J0=a[0][24]
 partition=max(abs((x[20]+y[1]-x[16])/A0) for x,y in zip(a,b))
 assert partition<1e-10
 w=pos(a,L);u=[b[0][7]]
 for x,y in zip(b,b[1:]):u.append(u[-1]+remainder(y[7]-x[7],L))
 def row(t):
  x,y=a[t],b[t]
  T,N,H,C,P=mom[t];F=mom[0][0]
  momentum=dict(total=T/F,mean=N/F,first=H/F,second=(T-N-H)/F,core_mean=C/F,core_first=P/F,mean_inside=C/N if abs(N/F)>1e-5 else None)
  return dict(momentum=momentum,**sample(a,t,w),first=x[20]/A0,second=y[1]/A0,core_first=(x[19]-y[3])/A0,core_second=y[3]/A0,share2=y[3]/y[1] if y[1]>1e-10*A0 else None,
      J2=y[2]/J0,core_J2=y[4]/J0,q2=atan2(y[6],y[5]) if y[3]>1e-10*A0 else None,q1=atan2(g[t][1],g[t][0]),lag1=remainder(y[7]-x[3],L),lag2=remainder(y[8]-x[3],L) if y[1]>1e-10*A0 else None,resultant1=y[9],resultant2=y[10])
 def rates(t):
  z=t+452
  X=interval(a,w,t,z,5)
  loss2=(b[t][4]-b[z][4])/J0
  s2=fsum(y[0] for y in b[t+1:z+1])/J0
  return dict(**X,loss2=loss2,source2=s2,net2=loss2+s2,ratio=s2/X['source'] if abs(X['source'])>1e-6 else None,first_velocity=(u[z]-u[t])/723.2)
 series=[row(t) for t in range(0,1809,113)]
 late=integrated(a,1356,1808)
 gate=series[-1]['core']<.6 and series[-1]['second']>.10 and late['loss']>0 and late['share']>.5
 return dict(partition=partition,volume=[c['m'],c['n']],amp=c['amp'],series=series,late=late,gate=gate,quarters=[rates(t) for t in range(0,1808,452)],gradient=gradients(c,w,g,5),gradient_first=gradients(c,u,g,5),max_J_drift=max(abs(x[24]/J0-1) for x in a),max_second=max(y[1]/A0 for y in b)),a
def main():
 out={}
 for i in (5,0):
  if not Path(f'packet{i}.txt').exists():continue
  v,a=periodic(i)
  ref=[list(map(float,l.split())) for l in (p/f'reference{int(i==0)}.txt').read_text().splitlines()]
  v['match']=compare(a,ref,904)
  R=[list(map(float,l.split())) for l in Path(f'../../round101/momentum/packet{int(i==5)}.txt').read_text().splitlines()]
  M=[list(map(float,l.split()[2:])) for l in Path(f'packet{i}.txt').read_text().splitlines() if l.startswith('momentum ')]
  v['momentum_error']=max(abs(x[k]-y[j])/R[0][3] for x,y in zip(R,M) for k,j in [(3,0),(4,1),(5,2),(6,4)])
  assert v['momentum_error']<1e-9
  d=read(r/f'packet{int(i==5)}.txt',30)
  ds=dict(core=d[-1][25]/d[0][24],second=(d[-1][16]-d[-1][20])/d[0][16])
  diffs={k:v['series'][-1][k]-ds[k] for k in ds}
  v.update(damped=ds,differences=diffs,sensitive=any(abs(x)>.05 for x in diffs.values()))
  v['passed']=max(v['match'].values())<1e-9 and (v['gate'] if i==5 else v['max_J_drift']<.001 and v['max_second']<.001)
  out[i]=v
  print(i,v['passed'],v['match'],v['series'][-1],v['quarters'][-1],diffs)
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
