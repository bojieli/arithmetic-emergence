from reduce import *
def evaluate(cases,forecast,gamma):
 rows=[]
 for i,v in cases.items():
  for d,y in v['dv'].items():
   p=forecast[i][d]
   row=dict(case=int(i),d=int(d),charge_error=p['Q']/y['0']['Q']-1,drift=p['drift'],leak=p['leak'],continuity=p['continuity'])
   for k in ('dv','dx','gradient'):
    s=cases[str(int(i)%2)]['dv'][d]
    static=s['1'][k]-s['0'][k]
    target=y['1'][k]-y['0'][k]
    pred=p[k]*gamma**(1 if k=='gradient' else 2)
    row[k]=dict(static=static,target=target,pred=pred,relative=abs(pred/target-1),normalized=abs((target-pred)/static),eligible=abs(target/static)>=.01,flip=pred*target<0)
   rows.append(row)
 checks={k:max(abs(r[k]) for r in rows) for k in ('charge_error','leak','continuity','drift')}
 summary={}
 for k in ('dv','dx','gradient'):
  z=[r[k] for r in rows]
  summary[k]=dict(count=len(z),flips=sum(a['flip'] for a in z),eligible=sum(a['eligible'] for a in z),max_error=max(a['relative'] for a in z),eligible_fail=sum(a['eligible'] and a['relative']>=.005 for a in z),max_scaled=max(a['normalized'] for a in z),scaled_fail=sum(a['normalized']>=.005 for a in z),median=statistics.median(a['relative'] for a in z))
 return dict(checks=checks,summary=summary,rows=rows)
if __name__=='__main__':
 out=evaluate(json.loads(Path('evaluation.json').read_text())['cases'],predictions(),.032)
 print(out['checks'],out['summary'])
 Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
