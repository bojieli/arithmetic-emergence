from extra import *
def derivative(c):
 i=c['index']+500
 rows=[list(map(float,t.split())) for t in Path(f'raw{i}.txt').read_text().splitlines()]
 assert len(rows)==c['steps']//8+1 and all(len(v)==66 and v[0]==i and v[1]==8*k and all(map(isfinite,v)) for k,v in enumerate(rows))
 out=[]
 for j in [2,34]:
  terms=list(zip(*(v[j:j+32] for v in rows)))
  def z(k):return [complex(a,b) for a,b in zip(terms[k],terms[k+1])]
  v,w,t=z(4),z(12),z(20)
  f=[-(x/q-.5*(y/q)**2).imag for q,y,x in zip(v,w,t)]
  odd=[-(y/q).imag for q,y in zip(v,w)]
  out.append(dict(even=f,odd=odd,nu=slope(phase(v)),A1=max(abs(x/terms[28][0]) for x in terms[29]),A2=max(abs(x/terms[28][0]) for x in terms[30])))
 return out
def measurement(c,control=False):
 i=c['i'];a=[i,i+1,i+2] if control else [i,c['index']*10+5,c['index']*10+6]
 data=[read(dict(c,i=j)) for j in a]
 out=[]
 for ref,p,m in zip(*data):
  def shift(v):return [-cmath.phase(x/y) for x,y in zip(v['wide'],ref['wide'])]
  x,y=shift(p),shift(m)
  out.append(dict(even=[(u+v)*.5 for u,v in zip(x,y)],odd=[(u-v)*.5 for u,v in zip(x,y)],nu=slope(phase(ref['wide'])),I=trap(ref['P2'])*c['strength']**2,speed=slope(ref['w'])))
 return out
def compare(v,w):
 a,b=v['odd'],w['odd']
 denom=sum(x*x for x in a)
 s=sum(x*y for x,y in zip(a,b))/denom
 return dict(odd_gain=s,odd_residual=sqrt(sum((x*s-y)**2 for x,y in zip(a,b))/denom),odd_peak=max(map(abs,b)),even=v['even'][-1],new_even=w['even'][-1],change=w['even'][-1]/v['even'][-1]-1)
def ratio(a,v):
 x,y=[t['even'][-1]/t['nu']/r['I'] for r,t in zip(a,v)]
 return x/y
def analyze(c,control):
 v=measurement(c if not control else matched()[c['index']])
 w=measurement(c,True) if control else derivative(c)
 return dict(index=c['index'],amp=c['amp'],components=list(map(compare,v,w)),ratio=ratio(v,v),new_ratio=ratio(w if control else v,w),new=w)
if __name__=='__main__':
 controls=[analyze(c,True) for c in repeats(matched())]
 estimates=[]
 for c in matched():
  try:estimates.append(analyze(c,False))
  except FileNotFoundError:
   if '--partial' in sys.argv:break
   raise
 for r in controls+estimates:print(r['index'],r['amp'],r['ratio'],r['new_ratio'],[x['odd_gain'] for x in r['components']],[x['change'] for x in r['components']])
 if '--partial' not in sys.argv:
  assert len(estimates)==12
  out=dict(controls=controls,derivatives=estimates)
  Path('interference.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
