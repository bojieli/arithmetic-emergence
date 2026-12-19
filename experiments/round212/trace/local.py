from static import D, K, e, ih, a2, cos, apply, matrix, Path, json
import random, math

def integer_test():
 rng=random.Random(212)
 sites=[(x,y) for x in range(5) for y in range(5)]
 for _ in range(32):
  a,b=({i:rng.randint(1,100) for i in sites} for axis in range(2))
  def face(x,y):
   return a[x%5,y%5]*b[(x+1)%5,y%5]*a[x%5,(y+1)%5]*b[x%5,y%5]
  for start in sites:
   x0,y0=start
   q={(x0,y0,0):1}
   for k in range(1,5):
    z={}
    for (x,y,c),v in q.items():
     for X,Y,d,w in [(x+1,y,0,a[x,y]),(x-1,y,0,a[(x-1)%5,y]),(x,y+1,x,b[x,y]),(x,y-1,-x,b[x,(y-1)%5])]:
      h=(X%5,Y%5,(c+d)%5)
      z[h]=z.get(h,0)-w*v
      h=(x,y,c)
      z[h]=z.get(h,0)+w*v
    q=z
    S=sum(face(x0+j,y0+i) for i in [-1,0] for j in [-1,0]) if k==4 else 0
    assert [q.get((x0,y0,j),0) for j in range(1,5)]==[S,0,0,S]
 return 32*len(sites)

def moments(r,s,x):
 m=[D(0)]*42
 for j in range(5):
  # H for y momentum 2πrj/5, shift x by j in the basis of R210
  H=matrix(r,s[-j:]+s[:-j])
  l=(x+j)%5
  v=[D(k==l) for k in range(5)]
  for i in range(len(m)):
   m[i]+=v[l]/5
   v=apply(H,v)
 return m

def time(m,d,n):
 c=[v*(-1)**i/math.factorial(2*i) for i,v in enumerate(m[:n+1])]
 def f(t):
  x=t*t
  v=c[-1]
  for j in range(n-1,0,-1):v=c[j]+x*v
  return d+x*v
 lo,hi=D(0),D(2)
 assert f(hi)<0
 for _ in range(174):
  t=(hi+lo)/2
  if f(t)>0:lo=t
  else:hi=t
 return t

def run(label,profile,base):
 p=D('.032')**2
 s=[a2/2-p*ih*x*(1/(1+p*x*x).sqrt()+e**3/(1+p*e**2*x*x).sqrt())/2 for x in profile]
 a=[K*(s[i]+s[(i+1)%5]) for i in range(5)]
 b=[2*K*x for x in s]
 assert min(a+b)>0 and 8*max(a+b)<D('1.7') # first root below t=2, derivative negative to pi/sqrt(1.7)
 rows=[]
 for x in range(5):
  m,n=(moments(r,s,x) for r in (1,2))
  assert max(abs(v-w) for v,w in zip(m[:4],n[:4]))<D('1e-49')
  diff=2*D(5).sqrt()*b[x]*(a[x]**2*b[(x+1)%5]+a[x-1]**2*b[x-1])
  assert abs(m[4]-n[4]-diff)<D('1e-49')
  rms=(m[1]/(4*K*a2)).sqrt()-1
  points={}
  for drop in ('.001','.01','.1','.5','1'):
   d=D(drop)
   t=[time(z,d,40) for z in (m,n)]
   err=max(abs(u-time(z,d,30)) for u,z in zip(t,(m,n)))
   assert err<D('1e-47')
   delta=t[0]/t[1]-1
   pred=diff*(2*d/m[1])**3/(40320*m[1])
   assert delta>0 and (d>D('.01') or abs(delta/pred-1)<D('.02'))
   ref=base[x]['points'][drop]['time'] if base else t
   rate=[u/v-1 for u,v in zip(ref,t)]
   if label=='0':assert max(abs(y-rms) for y in rate)<D('1e-47')
   points[drop]=dict(time=t,order_err=err,relative=delta,leading=pred,rate=rate,split=rate[0]-rate[1])
  rows.append(dict(rms=rms,mu=[m[:5],n[:5]],points=points))
 return rows
if __name__=='__main__':
 print(integer_test(),'sites')
 profiles=json.loads(Path('static.json').read_text())['20']
 out={'vac':run('vac',[D(0)]*5,None)}
 for label,q in profiles.items():out[label]=run(label,list(map(D,q['field'])),out['vac'])
 for label,r in out.items():
  print(label,'rms',[float(z['rms']) for z in r[:3]])
  for d in r[0]['points']:
   y=r[0]['points'][d]
   print(d,float(y['relative']),float(y['relative']/y['leading']),float(max(abs(z['points'][d]['split']) for z in r)))
 Path('results.json').write_text(json.dumps(out,default=str,indent=1))
