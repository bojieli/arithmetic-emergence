from forecast import *
import statistics
methods=['contracted','kinematic','plane','fixed','static']
def interp(z,j):
 i=max(1,min(len(z)-3,int(j)));f=j-i
 return sum(z[i+k]*math.prod((f-u)/(k-u) for u in range(-1,3) if u!=k) for k in range(-1,3))
def decision(x,reference,threshold):
 ok=[]
 for row,a,b in zip(reference,signal(x[2],6),signal(x[3],6)):
  ok.append(abs(row)>=threshold and min(abs(a),abs(b))>=.0002 and (a*row.conjugate()).real>0 and (b*row.conjugate()).real<0)
 return dict(all=sum(ok),late=sum(ok[480:]),sparse=[ok[j] for j in (480,540,600)])
def score(p):
 d=p['axis'];s=p['nominal']
 x=load(f'late{s}_{d}.txt')
 early=[list(map(float,line.split())) for line in Path(f'early{s}_{d}.txt').read_text().splitlines()]
 assert [q[1:] for q in early]==[z[:2] for z in x[4][0][:301]]
 p['late_speed']=velocity(x[4][0][300:])
 for q in p['cases']:
  j,R=q['j'],q['R']
  phase=[]
  for col,baseline in zip([4,6],q['pred']):
   obs=stats(x[R][j][-601:],col)
   minimum=.2 if col==4 else .0004 if j==1 else .0002
   valid=min(obs['min_amp'],baseline['rest']['min_amp'])>=minimum and max(obs['max_step'],baseline['rest']['max_step'])<=.9*math.pi
   e={k:obs['rate']/v-1 for k,v in baseline['values'].items()}
   ok={k:abs(z)<.001 and abs(obs['rate']-baseline['values'][k])<abs(obs['rate']-baseline['rest']['rate']) for k,z in e.items()}
   phase.append(dict(obs=obs,usable=valid,errors=e,passes=ok))
  q.update(phases=phase,usable=all(a['usable'] for a in phase),threshold={m:all(a['passes'][m] for a in phase) for m in methods})
  if j>=2:
   q['turns']=phase[1]['obs']['turns']-stats(x[R][1][-601:],6)['turns']
   q['rest_turns']=q['pred'][1]['rest']['turns']-p['cases'][1]['pred'][1]['rest']['turns']
   q['stable']=q['usable'] and max(abs(q['turns']),abs(q['rest_turns']))<=.25
 base=load('rest300.txt')
 alt=load(f"rest{p['ticks']}.txt",p["ticks"]) if Path(f"rest{p['ticks']}.txt").exists() else None
 signs=[]
 for R in radii:
  pr=next(c for c in p['cases'] if c['R']==R and c['j']==2)['pred'][1]
  refs={'moving':signal(x[R][1][-601:],6),'rest_pilot':[interp(signal_cache,(300+j)*p['p']) for signal_cache in [signal(base[R][1],6)] for j in range(601)]}
  for name,record in [('equal',base),('age',alt)]:
   if record is None:continue
   z=signal(record[R][2],6)
   for label in ['kinematic','contracted']:
    rate=pr['values'][label]/pr['rest']['rate']
    refs[name+'_'+label]=[interp(z,j*rate) for j in range(601)]
  signs.append(dict(R=R,diagnostics={k:decision(x[R],z,.0004 if k in ['moving','rest_pilot'] else .0002) for k,z in refs.items()}))
 p['signs']=signs
 return p
def summary(rows):
 out={}
 for tag,sub in [('all',rows),('wide',[r for r in rows if r['R']>=6])]+[(str(R),[r for r in rows if r['R']==R]) for R in radii]:
  good=[r for r in sub if r['usable']]
  stats={}
  for name in methods:
   errors=[[abs(x['errors'][name]) for x in r['phases']] for r in good]
   stats[name]=dict(passed=sum(r['threshold'][name] for r in good),unscreened=sum(r['threshold'][name] for r in sub),stable=sum(r['stable'] and r['threshold'][name] for r in good),mae=[statistics.fmean(col) for col in zip(*errors)],worst=[max(col) for col in zip(*errors)])
  out[tag]=dict(total=len(sub),usable=len(good),stable=sum(r['stable'] for r in good),stats=stats)
 return out
def main():
 verify('freeze')
 raw=Path('predictions.json').read_bytes()
 assert forecasts()==raw
 parts=[score(p) for p in json.loads(raw) if Path("late%d_%d.txt"%(p['nominal'],p['axis'])).exists()]
 out=dict(runs=parts)
 out['summary']={str(s):summary([r for p in parts if s==0 or p['nominal']==s for r in p['cases'] if r['j']>=2]) for s in [0]+speeds}
 complete=len(parts)==12 and all('age_contracted' in z['diagnostics'] for p in parts for z in p['signs'])
 out['complete']=complete
 Path('results.json' if complete else 'partial.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
 print('runs',len(parts),'complete',complete)
 for s,q in out['summary'].items():
  for name,y in q.items():
   if s!='0' and name not in ['wide','all']:continue
   print(s,name,y['total'],y['usable'],y['stable'],*[y['stats'][m]['passed'] for m in methods])
if __name__=='__main__':main()
