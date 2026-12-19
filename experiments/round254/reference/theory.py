from matrix import *
def measure(n,L,r,p,check=False):
 t=p*.2/n;Q=2*pi/L;h=.2/n
 k=K0/n**2;w=W-k
 s,v=eig(r,t);lam=k*s+4*w*sin(2.5*t)**2
 ell=axial(Q*h,k,w)
 E=interaction(r,t,v,k);Ew=interaction(0,Q*h,[1/sqrt(5)]*5,k)
 F=[2*D(ell)*z for z in (lam,E)] if r else [2*D(lam)*D(ell)*D(lam+ell)*z for z in (lam+ell,E+Ew)]
 theta,za,_=matrix(lam);_,zb,_=matrix(ell)
 omega=n*theta/.8;tau=2*pi/omega;T=L/40
 aa=1.+0j;bb=1.;ap=za;bp=zb.real;u=up=0j
 out={};target=round(T/h);a=36 if check else math.ceil((T-tau)/h)-4;b=84 if check else math.floor((T+tau)/h)+4
 for j in range(b):
  f=fp[j%4]
  u,up=(2+.04*(f-lam-ell))*u-up+.04*bb*aa,u
  aa,ap=(2+.04*(f-lam))*aa-ap,aa
  bb,bp=(2+.04*(f-ell))*bb-bp,bb
  if j+1>=a:out[j+1]=[aa,u]
 def pair(z):return [z.real,z.imag]
 if check:
  return dict(r=r,m=round(p/Q),za=pair(za),zb=zb.real,v=v,theta=theta,samples=[dict(t=j,carrier=pair(out[j][0]),response=[pair(x*out[j][1]) for x in F]) for j in [36,44,76,84]])
 def R(j):return ((out[j+4][1]/out[j+4][0]).imag-(out[j-4][1]/out[j-4][0]).imag)/(2*theta)
 g={j:.5+.5*cos(pi*(j*h-T)/tau) for j in range(a+4,b-3)}
 avg=sum(R(j)*q for j,q in g.items())/sum(g.values())
 return dict(n=n,L=L,r=r,p=p,raw=[x*R(target) for x in F],smooth=[x*avg for x in F])
def calculate():
 rows=[];C=beta/alpha
 for n in (4,16,64,128):
  for L in (1280,2560,5120,10240):
   for label,r,p in [('slow',0,.5),('fast',0,2.),('rest1',1,0.),('rest2',2,0.),('25',0,2*pi*n/5),('50',0,2*pi*n/10)]:
    x=measure(n,L,r,p);q=fast(p/n,0) if label.isnumeric() else C
    B=[q/C,1. if r else 0.]
    rows.append(dict(label=label,B=B,forecast=[C*b*cos(c*2*pi/40) for b in B],**x))
 return dict(rows=rows,check=[measure(1,20,r,2*pi*m/20,True) for r,m in [(0,2),(0,4),(1,0),(2,0)]])
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
