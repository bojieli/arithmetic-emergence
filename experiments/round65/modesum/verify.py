from run import *
def check():
 for k in ['analysis','protocol','freeze']:verify(k)
 a=json.loads(Path('profiles.json').read_text())
 for p in a:
  n=p['n']
  g=[math.exp(x) for x in p['log']]
  errors=[]
  for i,y in enumerate(g):
   lap=sum((.25 if abs(o)==1 else 1)*(g[(i+o)%n]-y) for o in (-1,1,-5,5))
   errors.append(lap/y+.2*math.log(y)-p['c'])
  print('stationary relative equation residual',n,max(map(abs,errors)))
  assert max(map(abs,errors))<3e-12
  lhs=sum(w*(a-b)**2 for j,w in [(1,.25),(5,1)] for a,b in zip(g,g[j:]+g[:j]))
  rhs=sum(y*y*(.2*math.log(y)-p['c']) for y in g)
  assert abs(lhs-rhs)<1.e-10
 results=json.loads(Path('results.json').read_text())
 assert len(results)==6
 modal=loadmodes()
 worst=0;checks=0;mask_changes=[]
 for case in results:
  s=case['s'];age=case['age']
  ref=modal[s,age,96]
  for order in orders[:-1]:
   x=modal[s,age,order]
   assert all(v[:3]==w[:3] for v,w in zip(x,ref))
  name=f'{s}_0_{age}.txt'
  for kind,folder in [('matched',''),('transfer','original')]:
   a,f=read(name,folder)
   assert len(a)==601
   for record in case['records']:
    k=record['k'];y=f[k];assert len(y)==601
    obs=signal(y,3);pred=signal(ref,3)
    dots=[[ (u*(v*cmath.exp(1j*j*math.pi/4)).conjugate()).real for j in range(8)] for u,v in zip(obs,pred)]
    correct=sum(d.index(max(d))==k and min(abs(u),abs(v))>=.0002 for d,u,v in zip(dots,obs,pred))
    assert 601-correct==record[kind]['full']['errors']
    w=[u*v.conjugate() for u,v in zip(obs,pred)]
    diff=list(accumulate([cmath.phase(e*d.conjugate()) for d,e in zip(w,w[1:])],initial=0.))
    worst=max(worst,abs(max(map(abs,diff))-record[kind]['tag']['drift']))
    checks+=1
   if not folder:
    # Check that a small center difference has not changed any mask lattice points.
    def width(c,j):return math.floor(1600+1.e-10-math.remainder(j-c/.2,500)**2)
    mask_changes.append(sum(max(-1,width(a[0][0],j))!=max(-1,width(ref[0][0],j)) for j in range(500)))
 assert worst<1e-10
 print('full traces checked',checks,'independent relative phase drift agreement',worst,'mask radius changes',mask_changes)
if __name__=='__main__':check()
