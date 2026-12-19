import math as m, json
# Trial psi^2 = M exp(-r^2/R^2)/(pi^(d/2)R^d); Phi = H exp(-r^2/R^2).
def calc(d,p,M,R):
 A=d*M/(2*R*R);B=d/2*(m.pi/2)**(d/2)*R**(d-2)
 C=(m.pi/(p+1))**(d/2)*R**d/(p+1);D=M*2**(-d/2)
 hi=min(D/(2*B),(D/((p+1)*C))**(1/p));lo=0.
 for _ in range(75):
  h=(lo+hi)/2
  if 2*B*h+(p+1)*C*h**p>D:hi=h
  else:lo=h
 G=B*h*h;U=C*h**(p+1);Q=D*h
 H=4*A+(d-2)**2*G+d*d*U-(2*(d-2)*G+d*(p+1)*U)**2/(4*G+(p+1)**2*U-Q)
 return dict(d=d,p=p,M=M,R=R,phi=h,E=A+G+U-Q,curv=H,der=-2*A+(d-2)*G+d*U)
def root(d,p,M):
 prev=None
 for i in range(-240,241):
  b=calc(d,p,M,2**(i/8))
  if prev and prev['der']<0<b['der']:
   lo=prev['R'];hi=b['R']
   for _ in range(55):
    r=(lo+hi)/2;t=calc(d,p,M,r)
    if t['der']<0:lo=r
    else:hi=r
   if t['E']<0 and t['curv']>0:return t
  prev=b
out=[]
for d in range(3,7):
 for p in (3,5):
  rows=[root(d,p,10.**m0) for m0 in range(-3,18)]
  ok=[v for v in rows if v]
  print(d,p,len(ok),ok[0] if ok else 'no finite negative minimum')
  out+=ok
open('general.json','w').write(json.dumps(out,indent=1))
