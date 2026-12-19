import json, math, pathlib, sys
from pathlib import Path
src=Path('../../round96/core')
sys.path.insert(0,str(src.resolve()))
from reduce import read,analysis,compare,pos,sample,cases
from velocity import gradients

def summaries(i):
 a=[]
 m=[];grad=[]
 for line in Path(f'packet{i}.txt').read_text().splitlines():
  w=line.split()
  if w[0]=='corr':
   t,center=map(int,w[1:3])
   z=list(map(float,w[3:]));assert len(z)==11
   assert t==7232+8*len(m) and all(map(math.isfinite,z))
   b=max(z[:5]);k=z.index(b)
   N0,N=z[5:7]
   H=math.hypot(*z[7:9]);B0,B=z[9:]
   x=dict(tick=t,center=center,shift=k,corr=H/math.sqrt(B0*B),Hnorm=math.sqrt(B/B0),
          phase=math.atan2(z[8],z[7]),norm=math.sqrt(N/N0),
          discrete=math.sqrt(max(0,(N0+N-2*b)/N0)),
          residual=math.sqrt(max(0,(B0+B-2*H)/B0)),
          harmonic=.4*B/N)
   assert abs(x['corr'])<=1.0000000001
   m.append(x)
  elif w[0]=='gradient':
   assert int(w[1])==len(grad)*8
   grad.append(list(map(float,w[2:])))
  elif w[0] not in ('profile','slices'):
   r=list(map(float,w));assert len(r)==30 and r[1]==len(a)*8
   a.append(r)
 assert len(a)==1809 and len(m)==905
 assert all(abs(v['center']*.2-a[v['tick']//8][3])<=.100000001 for v in m)
 assert m[0]['residual']<1e-7 and m[0]['discrete']<1e-7
 assert a==read(f'packet{i}.txt',30)
 limit=904 if i==2 else 0
 if i==2:
  v=read('packet1.txt',30)
  assert all(x[1:]==y[1:] for x,y in zip(a[:limit],v))
 base=analysis(a,i)
 tail=m[452:]
 def best(q):return min(q,key=lambda v:v['discrete'])
 cmin=min(v['corr'] for v in tail);rmax=max(v['residual'] for v in tail)
 d1,d2=best(tail[:226]),best(tail[226:])
 return dict(gradient=gradients(cases[i],pos(a),grad,i),core=base,best1=d1,best2=d2,cmin=cmin,rmax=rmax,
  coherent=cmin>=.98 and rmax<=.2,recurrent=max(d1['discrete'],d2['discrete'])<.20,
  final=m[-1],lowest=min(tail,key=lambda v:v['corr']),highest=max(tail,key=lambda v:v['residual']),
  strong_launch_match=limit)
def main():
 x={i:summaries(i) for i in (1,2,0) if Path(f'packet{i}.txt').exists()}
 out=dict(runs=x)
 for i in (0,1):
  if i not in x:continue
  v=[list(map(float,l.split())) for l in (src/f'reference{1-i}.txt').read_text().splitlines()]
  x[i]['early']=compare(read(f'packet{i}.txt',30),v,113)
 w=x[0]['core']['samples'][-1]
 out['forecast_error']=abs(w['J']-.202895634953)
 if 1 in x:out['calibrated']=w['J']<.30 and w['signal']<.25 and all(max(x[i]['early'].values())<.01 for i in (0,1))
 if 2 in x:
  a,b=[x[i]['core'] for i in (1,2)]
  out['action_removed']=a['samples'][2]['J']-b['samples'][2]['J']
  y={k:b['samples'][-1][k]/a['samples'][-1][k] for k in ('core','signal')}
  y['velocity']=b['quarter'][-1]['velocity']/a['quarter'][-1]['velocity']
  out['recovery_ratios']=y
  out['recovered']=all(abs(p-1)<=.10 for p in y.values())
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
 for i,z in x.items():print(i,z['cmin'],z['rmax'],z['best1']['discrete'],z['best2']['discrete'],z['coherent'],z['recurrent'])
 print(out.get('recovery_ratios'))
if __name__=='__main__':main()
