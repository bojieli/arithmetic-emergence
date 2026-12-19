"""Compute held-out diagnostics, requiring no GPU or network."""
from forecast import *

def check(j):
 m,s,k,L,A=j['cfg']
 return ('X' if m==5 else 'W',s,round(k-20,2))

def score():
 verify('protocol');verify('frozen')
 raw=json.loads(Path('frozen.json').read_text())
 early,late=read('early'),read('late')
 assert all(v[:101]==early[key] for key,v in late.items())
 pairs=[]
 retrospective=forecast('late',512)
 for r,l in zip(raw,retrospective):
  m,s,k,L,A=r['cfg']
  assert l['cfg']==r['cfg']
  x,y=late[m,s,k,L,A],late[m,s,20,L,A]
  zz=x+y
  phases=lambda x:[phase([t[j] for t in x]) for j in (4,5)]
  observed=phases(x);rest=phases(y)
  dx=positions(x,L)
  rate=fit(dx[150:])
  v_net=(dx[-1]-dx[0])/240.
  vmax=max(abs(a-b)/.4 for a,b in zip(dx,dx[1:]))
  core=min(z[2] for z in zz);tag=min(z[3] for z in zz)
  mag=min(z[6] for z in zz);strength=min(z[7] for z in zz)
  gap=max(abs(z[1]) for z in zz)
  dp=max(abs(a-b) for p in observed+rest for a,b in zip(p,p[1:]))
  failures=[name for name,passed in dict(transport=abs(v_net)>=.1 and vmax<math.sqrt(1+.01/s**2),core=min(core,tag)>=.5,amp=min(mag,strength)>=.2,separation=gap<=2,sampling=dp<.9*math.pi).items() if not passed]
  metrics={}
  for name,curves in {**r['predictions'],**l['predictions'],'coordinate':[p[150:] for p in rest]}.items():
   series=[]
   for z,yhat,comparator in zip(observed,curves,rest):
    m0=fit(z[150:]);m1=fit(yhat);m2=fit(comparator[150:])
    err=m0/m1-1
    rms=math.sqrt(statistics.fmean((a-b)**2 for a,b in zip(z[150:],yhat)))
    series.append(dict(observed=m0,predicted=m1,relative_error=err,rms=rms,passes=abs(err)<.001 and abs(m0-m1)<abs(m0-m2)))
   metrics[name]=dict(slopes=series,passes=not failures and all(z['passes'] for z in series))
  tail=[z[14]/z[8] for z in x[150:]]
  pairs.append(dict(cfg=[m,s,k,L,A],local_gap=max(abs(z[17]) for z in zz),local_share=min(z[18] for z in zz),failures=failures,net_speed=v_net,early_speed=r['velocity'],late_speed=rate,speed_err=rate-r['velocity'],vmax=vmax,core=core,tag=tag,mag=mag,strength=strength,gap=gap,max_increment=dp,
     early_tail=r['tail'],mean_late_tail=statistics.fmean(tail),min_late_tail=min(tail),max_late_tail=max(tail),last_tail=tail[-1],last_tail_offset=x[-1][15],energy_drift=max(abs(z[8]/x[0][8]-1) for z in x),early_energy_ratio=r['local'],late_energy_ratio=avg(x[150:],13)/avg(y[150:],13),metrics=metrics))
 assert len(pairs)==96
 return pairs
def summarize(rows,screen=True):
 good=[r for r in rows if not r['failures'] or not screen]
 methods={}
 for name in rows[0]['metrics']:
  ms=[r['metrics'][name] for r in good]
  d=dict(passes=sum(all(z['passes'] for z in m['slopes']) for m in ms))
  for j,label in enumerate(['carrier','tag']):
   e=[abs(m['slopes'][j]['relative_error']) for m in ms]
   residual=[m['slopes'][j]['rms'] for m in ms]
   if e:d[label]=dict(mean=statistics.fmean(e),worst=max(e),median=statistics.median(e),rms_mean=statistics.fmean(residual),rms_max=max(residual))
  methods[name]=d
 return dict(total=len(rows),usable=len(good),methods=methods)
def main():
 rows=score()
 stats={'strict':summarize(rows),'diagnostic':summarize(rows,False)}
 for index,values in [(1,[8,16]),(3,[160,640]),(4,[.8,1.,1.2]),(2,[20.32,20.58,20.76,20.90])]:
  for val in values:
   sub=[r for r in rows if r['cfg'][index]==val]
   stats[str(val)]=summarize(sub)
   stats[str(val)+'_unscreened']=summarize(sub,False)
 local=[r for r in rows if not (set(r['failures'])-{'separation'}) and r['local_gap']<=2]
 stats['local_only']=summarize(local,False)
 Path('results.json').write_text(json.dumps(dict(stats=stats,runs=rows),indent=2,allow_nan=False)+'\n')
 for key,d in stats.items():print(key,d['total'],d['usable'],{k:y['passes'] for k,y in d['methods'].items()})
if __name__=='__main__':main()
