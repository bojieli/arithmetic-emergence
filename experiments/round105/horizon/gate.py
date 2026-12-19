"""Test the frozen A-presence gate using only the same 500 observations."""
from run import *
from collections import Counter
def features(u):
 seq=[];history=[];delta=[]
 scale=1<<32
 for k in range(len(u)//502):
  row=[round(x*scale) for x in u[502*k:502*k+500]]
  seq.append(sum((x/scale)*w for x,w in zip(row,weights)))
  totals=[sum(row[j:j+5]) for j in range(0,500,5)]
  delta.append(0. if k<8 else max(abs(a-b) for a,b in zip(totals,history[k-8]))/(5*scale))
  history.append(totals)
 return seq,delta
def study(key):
 old=key.startswith('old')
 key0=key[3:] if old else key
 d,s=map(int,key0.split('-'))
 folder=Path('../../round104/window') if old else Path('.')
 size=112 if old else 240
 if key=='old5-400':
  folder=Path('../../round103/travel')
  key0='5'
  size=34
 thresholds=(.001,.0001,.01)
 outputs={theta:[] for theta in thresholds}
 with (folder/(key0+'.bin')).open('rb') as f:
  for i in range(288 if s==400 else 36):
   a,b=i//6%6-1,i%6-1
   phase=i//36
   group='active' if min(a,b)>=0 else 'empty' if max(a,b)<0 else 'B' if a<0 else 'A'
   u=array('d')
   u.fromfile(f,size*502)
   if sys.byteorder!='little':u.byteswap()
   seq,delta=features(u)
   for theta in thresholds:
    t0=next((k for k,x in enumerate(delta) if x>theta),None)
    t,c=detect(seq[t0:],1e-9) if t0 is not None else (None,None)
    if t is not None:t+=t0
    result='quiet' if c is None else 'false'
    if group=='active':
     result='abstain' if c is None else 'correct' if c==a*b%5 else 'wrong'
    outputs[theta].append(dict(group=group,a=a,b=b,phase=phase,gate_lag=t0-9-phase if t0 is not None else None,
        peak=max(delta),lag=t-9-phase if t is not None else None,code=c,result=result,
        gradient_bound=gradient(u,t,40) if result=='correct' else None))
  assert not f.read()
 summary={}
 for theta,trials in outputs.items():
  summary[theta]={}
  for group in ['active','A','B','empty']:
   subset=[r for r in trials if r['group']==group]
   lag=[r['lag'] for r in subset if r['lag'] is not None]
   summary[theta][group]=dict(counts=dict(Counter(r['result'] for r in subset)),flag=sum(r['gate_lag'] is not None for r in subset),
     min_peak=min(r['peak'] for r in subset),max_peak=max(r['peak'] for r in subset),
     first=min(lag,default=None),last=max(lag,default=None),
     worst_gradient=max((r['gradient_bound'] for r in subset if r['result']=='correct'),default=None))
  print(key,theta,summary[theta]['active'],[(g,summary[theta][g]['flag'],summary[theta][g]['counts']) for g in ('A','B','empty')],flush=True)
 Path('gate-'+key+'.json').write_text(json.dumps(dict(summary=summary,trials=outputs),indent=1))
if __name__=='__main__':
 for key in sys.argv[1:] or ['old5-400','old10-400','old20-400','old40-400','40-400','40-800','30-400']:study(key)
