from launch import *
import math,statistics,struct
def rms(a):return math.sqrt(statistics.mean(x*x for x in a))
def read(i):
 c=design['cases'][i];p=design['params']
 z=list(struct.iter_unpack('<12d',Path(f'coefficient{i}.bin').read_bytes()))
 assert len(z)==2*(8*c['L']*c['sub']+1)
 scale=.032**2*p['rho']*p['W']*c['L']/c['Q']
 out={}
 for j,d in enumerate(c['goals']):
  channels={}
  for k in range(12):
   a=k//6;b=k%6//3;l=k%3
   key='IS'[b]+'IS'[a]
   channels.setdefault(key,[]).append(scale*c['reception'][a][l]*math.fsum(t[k] for t in z[j::2]))
  out[d]=dict(channels=channels,full=sum(map(sum,channels.values())),blend=sum(channels['II']))
 return out
def stats(v):
 a=list(map(abs,v));return dict(n=len(a),rms=rms(a),maximum=max(a),minimum=min(a)) if a else dict(n=0)
def main():
 c=design['cases']
 raw={i:read(i) for i in range(len(c)) if Path(f'coefficient{i}.bin').exists()}
 prior=json.loads(Path('comparison.json').read_text())['rows'] if Path('comparison.json').exists() else []
 index={(x['family'],x['j'],x['L'],x['t'],x['d']):x for x in prior if x['D']==2 and x['t']==32}
 rows=[];err=[];space=[];time=[];summary={}
 for i,record in raw.items():
  x=c[i];f=x['family'];j=x['j'];L=x['L'];t=x['sub'];D=x['D']
  E=x['A']**2*x['mass']*.5*(x['w']**2/design['params']['alpha']+x['m1']+design['params']['W']*x['gradient'])
  err.append(abs(E/x['energy']-1))
  for d,a in record.items():
   v=x['goals'][d];goal=v['value'];ratio=a['blend']/a['full'];way='counter' if x['probe']<0 else 'parallel'
   r=dict(i=i,family=f,j=j,L=L,t=t,D=D,d=int(d),direction=way,v=x['source'],u=x['probe'],goal=v,reference=abs(goal/x['static'][d]),ratio=ratio,relative=ratio/v['scalar']-1,full=a['full']/goal,blend=a['blend']/goal)
   rows.append(r)
   comp=index.get((f,j,L,t,int(d)))
   if comp:
    assert abs(comp['goal']['value']/goal-1)<1e-10
    space.append(dict(i=i,d=d,L=L,full=r['full']-comp['full'],blend=r['blend']-comp['blend'],scalar=(r['blend']-comp['blend'])/v['scalar']))
 ix={(r['family'],r['j'],r['L'],r['t'],r['d']):r for r in rows}
 for x in rows:
  if x['t']!=64:continue
  y=ix.get((x['family'],x['j'],x['L'],32,x['d']))
  if y:time.append(dict(i=x['i'],d=x['d'],full=x['full']-y['full'],blend=x['blend']-y['blend'],scalar=(x['blend']-y['blend'])/x['goal']['scalar']))
 checks=dict(completed=len(raw),missing=[i for i in range(len(c)) if i not in raw],energy=max(err),quadrature=design['quadrature'],weak=sum(r['reference']<.05 for r in rows),flips={k:sum(r[k]<0 for r in rows) for k in ('full','blend')})
 for name,w in [('space',space),('time',time)]:
  checks[name]={}
  for k in ('full','blend','scalar'):
   z=stats(q[k] for q in w);z['fails']=sum(abs(q[k])>=(.02 if k=='scalar' else .005) for q in w)
   checks[name][k]=z
 for f in (0,1):
  for way in ('counter','parallel'):
   for L,t in ((16,32),(32,32),(32,64)):
    w=[r for r in rows if r['family']==f and r['direction']==way and r['L']==L and r['t']==t]
    if not w:continue
    y=dict(relative=stats(x['relative'] for x in w),full_error=stats(x['full']-1 for x in w),blend_error=stats(x['blend']/x['goal']['scalar']-1 for x in w))
    for k in ('full','blend'):y[k]={z:stats(x[k]-x['goal'][z] for x in w) for z in ('lapse','scalar','rank','tensor')}
    summary[f'{f}_{way}_{L}_{t}']=y
 print(checks)
 for k,y in summary.items():print(k,y['full_error'],y['blend_error'],y['relative'])
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,raw=raw,space=space,time=time),indent=2)+'\n')
if __name__=='__main__':main()
