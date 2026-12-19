from pathlib import Path
import math,cmath,json
def read(file):
 data={}
 for line in file.read_text().splitlines():
  l=line.split();m,condition,a,b,t=map(int,l[:5]);v=list(map(float,l[7:]))
  q=complex(*v[-2:]);k=3*round(5*cmath.phase(q*q)/(2*math.pi))%5 if abs(q)>1e-12 else None
  data[condition,a,b,t]=dict(phase=k,ok=k==a*b%5,local=v[1],total=v[0],absolute=abs(q),re=q.real,im=q.imag)
 assert len(data)==450
 return data
ref=read(Path('../../round59/volume/150.txt'))
new=read(Path('150.txt'))
summary=[]
for t in range(180,301,15):
 rows=[]
 for a in range(5):
  for b in range(5):
   base=ref[0,a,b,t];inner=new[0,a,b,t];outer=new[1,a,b,t]
   u=inner['local']/base['local'];v=outer['local']/base['local']
   residual=math.hypot(inner['re']+outer['re']-base['re'],inner['im']+outer['im']-base['im'])
   if t==180:assert residual<1e-9
   ok=base['ok'] and inner['ok'] and u>=.5 and v<.1
   rows.append(dict(a=a,b=b,base=base,inner=inner,outer=outer,preserved=u,exterior=v,pass_all=ok,residual=residual))
 passes=sum(r['pass_all'] for r in rows);nz=sum(r['pass_all'] and r['a']*r['b']!=0 for r in rows)
 summary.append(dict(t=t/5,rows=rows,passes=passes,nonzero=nz))
 print(t/5,*[sum(r[k]['ok'] for r in rows) for k in ['base','inner','outer']],passes,nz,*[round(f(r[k] for r in rows),4) for k in ['preserved','exterior'] for f in (min,max)])
Path('results.json').write_text(json.dumps(summary,indent=1))
