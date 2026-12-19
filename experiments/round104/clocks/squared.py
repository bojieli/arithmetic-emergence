from forecast import *
def evaluate(rows):
 vals=[]
 const=2*design(1,0.)['frequency']*coefficient(1,0.)
 for i,v in enumerate(rows):
  x=v['wide']['end']
  a=[]
  for p in x['components']:
   w=design(p['r'],p['q'])['frequency']
   u=2*w*p['phase']/p['integral']
   a.append(dict(r=p['r'],omega=w,measured=u,predicted=2*w*p['pred']['beta'],bare_error=abs(const/u-1)))
  z=a[0]['measured']/a[1]['measured']
  vals.append(dict(i=i,components=a,ratio=z,minimax=match_error(z),metric_minimax=x['shared_minimax']))
 fit=vals[4]['components'][0]['measured']
 errs=[]
 for v in vals:
  for p in v['components']:
   p['transfer']=abs(fit/p['measured']-1)
   if v['i']<12 and not(v['i']==4 and p['r']==1):errs.append(p['transfer'])
 bare=[p['bare_error'] for v in vals[:12] for p in v['components']]
 return dict(rows=vals,constant=const,fit=fit,max_pair_error=max(x['minimax'] for x in vals[:12]),passes5=sum(x['minimax']<=.05 for x in vals[:12]),metric_passes5=sum(x['metric_minimax']<=.05 for x in vals[:12]),bare_passes=sum(v<=.2 for v in bare),bare_max=max(bare),transfer_passes=sum(v<=.2 for v in errs),transfer_max=max(errs),transfer_median=statistics.median(errs))
if __name__=='__main__':
 d=evaluate(json.loads(Path('results.json').read_text())['rows'])
 print({k:v for k,v in d.items() if k!='rows'})
 Path('squared.json').write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
