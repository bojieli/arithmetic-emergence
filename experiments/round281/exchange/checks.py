from panel import *
z=json.load(open('primary.json'));S=json.load(open('smooth.json'))
assert len(z)==768 and all(not x.get('failed')for x in z)
for x in z:
 assert max(x[k]for k in ['gauge','energy','match','div'])<1e-8
 if x['l']==1:assert x['max_filter']<1e-50
 else:assert x['min_filter']>.2 and x['smallest']>.1 and x['error']<1e-7 and x['flat']==1
def curvature(r):
 E,V=cell(r,0.,0.)
 def derivative(u,axis):
  if not axis:return [-1j*(u[(j+1)%5]-u[j-1])for j in range(5)]
  return [2*sin(tau*r*j/5)*u[j] for j in range(5)]
 def inner(v,w):return sum(a.conjugate()*b for a,b in zip(v,w))
 return -2*sum((inner(u,derivative(V[0],0)).conjugate()*inner(u,derivative(V[0],1))).imag/(v-E[0])**2 for u,v in zip(V[1:],E[1:]))
for x in S:
 k=curvature(x['r'])*.48*(.2/x['n'])**2
 if x['n']==128:
  print('small',x['r'],x['phase'],k)
  assert abs(x['phase']/k-1)<1e-5
extra=[]
for offset in [.14,.07]:
 for r in (1,2,-1,-2):
  for n in (2,8):
   for a,b in [(1,2),(3,4)]:
    try:extra.append(dict(offset=offset,**event(r,n,a,b,7,offset=(offset,0))))
    except ValueError:extra.append(dict(offset=offset,r=r,n=n,a=a,b=b,failed=True))
for u in [.14,.07]:
 v=[x for x in extra if x['offset']==u and not x.get('failed')]
 print(u,len(v),max(x['error'] for x in v),min(x['smallest']for x in v))
 assert all(x['error']<1e-7 and x['smallest']>.05 for x in v)
Path('extra.json').write_text(json.dumps(extra,indent=1))
