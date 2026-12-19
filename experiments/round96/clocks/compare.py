from run import *
def derivative(c):
 i=c['index']+500
 d=[list(map(float,t.split())) for t in Path(f'raw{i}.txt').read_text().splitlines()]
 assert len(d)==41 and all(len(s)==66 and s[0]==i and s[1]==j*8 and all(map(isfinite,s)) for j,s in enumerate(d))
 terms=[]
 for j in (2,34):
  values=list(zip(*(q[j:j+32] for q in d)))
  def z(a):return [complex(x,y) for x,y in zip(values[a],values[a+1])]
  def coeff(a,factor):
   return [factor*(v2/v0-.5*(v1/v0)**2).imag for v0,v1,v2 in zip(z(a),z(a+8),z(a+16))]
  item=dict(X=coeff(0,c['m']*h/tau),W=coeff(2,c['m']*h/tau),vacuum_A=values[28][0],A0_drift=max(abs(x/values[28][0]-1) for x in values[28]),A1=max(abs(x/values[28][0]) for x in values[29]),A2=max(abs(x/values[28][0]) for x in values[30]))
  for key,a,b in [('wide',4,24),('thin',6,26)]:
   item[key]=dict(fixed=coeff(a,-1),derivative=[-(x/y).imag for x,y in zip(z(b),z(a))],odd=[-(x/y).imag for x,y in zip(z(a+8),z(a))],vacuum=phase(z(a)))
  terms.append(item)
 shift=avg(*(x['W'] for x in terms))
 clock={}
 for k in ['wide','thin']:
  for comp in terms:
   v=comp[k];v['shifted']=[x+y*s for x,y,s in zip(v['fixed'],v['derivative'],shift)]
  clock[k]={t:relation(*(v[k][t] for v in terms)) for t in ['fixed','shifted','odd','vacuum']}
 return dict(index=c['index'],terms=terms,delta=shift,clock=clock)
def error(p,y):
 e=[abs(a-b) for a,b in zip(p,y)]
 return dict(n=len(e),sign=sum(a*b>0 for a,b in zip(p,y)),median=statistics.median(e),maximum=max(e),normalized=sum(e)/sum(map(abs,y)))
def stats2(p,d):
 out={}
 for key in ['thin','wide']:
  out[key]={}
  for mode in ['fixed','shifted']:
   a=error([x['clock'][key][mode][-1] for x in p],[x['clock'][key][mode] for x in d])
   a['passed']=a['sign']==a['n'] and a['normalized']<.01
   obs='phase' if mode=='fixed' else 'tracked'
   a['trace']=error([v for x in p for v in x['clock'][key][mode]],[v for x in d for v in x['clock'][key][obs]])
   out[key][mode]=a
 out['motion']=error([x['delta'][-1] for x in p],[x['delta'][-1] for x in d])
 out['bend']=error([slope(r['X'][-11:])-slope(r['X'][:11]) for x in p for r in x['terms']],[r['X']['bend'] for x in d for r in x['components']])
 return out
if __name__=='__main__':
 partial='--partial' in sys.argv
 original=score(True)['rows'] if partial else json.loads(Path('results.json').read_text())['rows']
 p=[]
 for obs in original:
  try:r=derivative(obs['case'])
  except FileNotFoundError:
   if partial:break
   raise
  p.append(r)
  print(r['index'],*[f"{x:.6g}" for x in [r['clock']['wide']['fixed'][-1],obs['clock']['wide']['fixed'],r['delta'][-1],obs['delta'][-1],r['clock']['thin']['fixed'][-1],obs['clock']['thin']['fixed']]])
 if p:print(stats2(p,original[:len(p)])['wide']['fixed'])
 if not partial:
  assert len(p)==24
  out=dict(predictions=p,primary=stats2(p[:16],original[:16]),prospective=stats2(p[8:16],original[8:16]),controls=stats2(p[16:],original[16:]))
  Path('derivatives.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
