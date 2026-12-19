from launch import *
def stats(a,t=.001):
 v=list(map(abs,a));return dict(n=len(v),maximum=max(v),minimum=min(v),fails=sum(y>=t for y in v))
def main():
 x=json.loads(Path('predictions.json').read_text());lines=Path('observations.txt').read_text().splitlines()
 assert len(lines)==len(jobs())==304
 direct=[]
 for (i,j,z),line in zip(jobs(),lines):
  pred=x[i]['obs'][j];obs=float(line)
  direct.append(dict(i=i,j=j,amp=z[7],observed=obs,error=(obs-pred)/max(1.,abs(pred))))
 checks=dict(direct=stats([z['error'] for z in direct],.0001))
 summary={}
 for law in (0,1):
  v=[r for r in x if r['n']==512 and r['law']==law];w=[r for r in v if not r['r']]
  z=dict(smooth=stats([a-b for r in v for a,b in zip(r['obs'],r['target'])]),neutral_minimal=stats([a-b for r in w for a,b in zip(r['obs'],r['minimal'])]))
  for k in (False,True):
   z['charged_swap' if k else 'neutral_swap']=stats([r['obs'][0]-r['obs'][1]-r['swap_target'] for r in v if bool(r['r'])==k])
   z['resonant' if k else 'nonresonant']=stats([r['obs'][j]-r['target'][j]+change*r['change'] for r in w if r['resonant']==k for change in (-1,1) for j in (0,1)])
  summary[str(law)]=z
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,direct=direct),indent=2)+'\n')
if __name__=='__main__':main()
