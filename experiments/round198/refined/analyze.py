from reduce import *
def read(name):return json.loads(Path(name+'.json').read_text())
inputs=read('inputs')
stations=(-30,-24,24,30)
def raw(i):
 cfg=inputs[i//2];n=cfg['ref']*40+2
 logs=Path(f'forecast{i}.log').read_text().splitlines()
 assert [int(t.split()[1]) for t in logs if t.startswith('station ')]==[d*5*cfg['ref'] for d in stations]
 rows=list(struct.iter_unpack('<7d',Path(f'forecast{i}.bin').read_bytes()))
 assert len(rows)==4*n
 return {str(d):prediction(rows[j*n:j*n+n]) for j,d in enumerate(stations)}
def stats(rows):
 if not rows:return {}
 return {k:dict(n=len(rows),passed=sum(x['errors'][k]<.1 for x in rows),median=statistics.median(x['errors'][k] for x in rows),max=max(x['errors'][k] for x in rows)) for k in ('clock','bond','constant')}
def main():
 cases={i:raw(i) for i in range(2*len(inputs)) if Path(f'forecast{i}.bin').exists()}
 prior=read('matched')['cases'];old=read('validation');measure=read('n100')['cases']
 checks={k:max(x[k] for c in cases.values() for x in c.values()) for k in ('continuity','leak','drift')}
 def dv(i,d):return .032**2*cases[i][str(d)]['dv']
 score=[]
 for i in range(10):
  if i not in cases:continue
  for d in stations:
   if i<2:
    target=old[str(i+4)][str(d)]['dv']*.032**2
    static=old[str(i)][str(d)]['dv']*.032**2
   else:
    target=measure[str(i+6)]['dv'][str(d)]['response']
    static=measure[str(8+i%2)]['dv'][str(d)]['response']
   score.append(dict(i=i,d=d,pred=dv(i,d),target=target,error=abs((dv(i,d)-target)/static)))
 checks['block']=max(x['error'] for x in score if x['i']<2)
 checks['against_full']=max((x['error'] for x in score if x['i']>=2),default=None)
 rows=[];changes=[];summary={}
 coarse=read('predictions')
 for n,b in [(100,2),(120,10),(150,24)]:
  for match in ('fraction','absolute'):
   if match=='absolute' and n==100:continue
   for j in (1,2,3):
    i=b+2*(j+(3 if match=='absolute' else 0));cfg=inputs[i//2]
    if i+1 not in cases:continue
    for d in stations:
     for ref in (1,2):
      if ref==1:
       offset={100:0,120:8,150:16}[n]
       src=lambda k:.032**2*prior[str(offset+k)][str(d)]['total']['dv']
       active=[src(2*j+k) for k in range(2)];static=[src(0),src(1)]
       c=coarse[j]
      else:
       active=[dv(i,d),dv(i+1,d)];static=[dv(b,d),dv(b+1,d)];c=cfg
      a,p=[v/z for v,z in zip(active,static)]
      D=p/a
      row=dict(side=n,ref=ref,match=match,fraction=.2*j,d=d,active=active,static=static,v=c['v'],c=c['c'],full=a,blend=p,D=D,small=abs(a)<.05,errors={k:abs(D-c[k]) for k in ('clock','bond','constant')})
      rows.append(row)
     a,z=rows[-2:]
     changes.append(dict(kind='spacing',side=n,match=match,fraction=.2*j,d=d,diff=z['D']-a['D'],small=a['small'] or z['small']))
 for x in rows:
  if x['side']!=150:continue
  y=next(z for z in rows if z['side']==120 and all(z[k]==x[k] for k in ('ref','fraction','match','d')))
  changes.append(dict(kind='volume',ref=x['ref'],match=x['match'],fraction=x['fraction'],d=x['d'],diff=x['D']-y['D'],small=x['small'] or y['small']))
 for match in ('fraction','absolute'):
  for n in (100,120,150):
   for r in (1,2):
    z=[x for x in rows if x['match']==match and x['side']==n and x['ref']==r]
    if z:summary[f'{n}_{r}_{match}']=dict(all=stats(z),retained=stats([x for x in z if not x['small']]))
 print(checks)
 for m in ('spacing','volume'):
  w=[abs(x['diff']) for x in changes if x['kind']==m and not x['small']]
  if w:print(m,len(w),sum(t<.05 for t in w),max(w))
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,cases=cases,score=score,rows=rows,changes=changes),indent=2)+'\n')
if __name__=='__main__':main()
