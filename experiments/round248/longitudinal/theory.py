from matrix import *
def parameters(n,r,L,p,law):
 Q=2*pi/L;h=.2/n
 k=K0/n**2;w=W-k
 mu,v=eig(r,0.)
 def lam(t):return k*mu+axial(h*t,k,w)
 f=[k,w];g=[.8*k,.2*k]
 def interaction(t):return k*mu+(axial(h*t,k,w) if not law else 4*k*(.8*sin(h*t/2)**2+.2*sin(2*h*t)**2))
 ell=axial(h*Q,k,w);F=interaction(Q)-k*mu
 coeff=[.02*D(ell)*(interaction(p)+interaction(p+j*Q)-F) for j in (1,-1)]
 acts=[lam(p),lam(p+Q),lam(p-Q),ell]
 theta,za,_=matrix(acts[0]);zb=matrix(ell)[1].real
 temporal=[[2+.04*(f-z) for f in fp] for z in acts]
 hops=[(j,k if abs(j)==1 else w if abs(j)==5 else 0.,(.8*k if abs(j)==1 else .2*k if abs(j)==4 else 0.) if law else (k if abs(j)==1 else w if abs(j)==5 else 0.)) for j in (1,-1,4,-4,5,-5)]
 shifts=[(.1*j,l,x,cmath.exp(1j*p*h*j),cmath.exp(1j*Q*h*j)) for j,l,x in hops]
 # Derivative of the transfer trace by differentiation of its four factors.
 A,B,U,V=1.,0.,0.,1.;a0,b0,c0,d0=0.,0.,0.,0.
 for z in temporal[0]:
  a0,b0,c0,d0=z*a0-.04*A-c0,z*b0-.04*B-d0,a0,b0
  A,B,U,V=z*A-U,z*B-V,A,B
 speed=-(a0+d0)*n/(1.6*sin(theta))*h*(2*k*sin(p*h)+10*w*sin(5*p*h))
 return dict(coeff=coeff,temp=temporal,za=za,zb=zb,shifts=shifts,speed=speed,omega=n*theta/.8,Q=Q,h=h,D=D(ell),v=v)
def calibration(n,law,offset):
 k=K0/n**2;w=W-k;h=.2/n
 ll=axial(h,k,w);E=ll if not law else 4*k*(.8*sin(h/2)**2+.2*sin(2*h)**2)
 def angle(z):
  a,b,c,d=1.,0.,0.,1.
  for f,y in zip(fp,e):
   g=2+.04*(f-ll+2*z*y*E*D(ll)**2)
   a,b,c,d=g*a-c,g*b-d,a,b
  return math.acos(.5*(a+d))
 return -(angle(offset)-angle(-offset))/(2*offset*angle(0.))
def observe(par,aa,ap,plus,prior,minus,old,bb,phase):
 z=cmath.exp(1j*phase);y=z.conjugate();u=z*plus+y*minus;prev=z*prior+y*old
 q=(aa.conjugate()*ap).imag/.2
 dq=(u.conjugate()*ap+aa.conjugate()*prev).imag/.2
 j0=j1=0.
 for mult,w,E,s,t in par['shifts']:
  at=z*t
  dx=at*plus+at.conjugate()*minus
  current=(s*aa.conjugate()*aa).imag
  j0+=mult*w*current
  j1+=mult*(w*(s*(u.conjugate()*aa+aa.conjugate()*dx)).imag-E*bb*par['D']*(z.real+at.real)*current)
 return j0/q,(j1-j0*dq/q)/q
def run(n,r,L,p,law,T,check=False):
 params=parameters(n,r,L,p,law)
 ta,tx,ty,tb=params['temp'];plus=prior=minus=old=0j
 aa=1.+0j;ap=params['za'];bb=1.;bp=params['zb'];cx,cy=params['coeff']
 Q=params['Q'];h=params['h'];v=params['speed'];tau=2*pi/params['omega']
 bias=calibration(n,law,1e-4)
 raw=[];weighted=[0.,0.];total=0.;target=round(T/h)
 start=target if check else math.ceil((T-tau)/h)
 end=target if check else math.floor((T+tau)/h)
 for j in range(end):
  ix=j%4
  plus,prior=tx[ix]*plus-prior+cx*bb*aa,plus
  minus,old=ty[ix]*minus-old+cy*bb*aa,minus
  aa,ap=ta[ix]*aa-ap,aa
  bb,bp=tb[ix]*bb-bp,bb
  t=j+1
  if t<start:continue
  if check:
   z=observe(params,aa,ap,plus,prior,minus,old,bb,0.)[1]
   y=observe(params,aa,ap,plus,prior,minus,old,bb,pi/2)[1]
   return [z,-y]
  phase=pi/2+Q*v*t*h
  v0,dv=observe(params,aa,ap,plus,prior,minus,old,bb,phase)
  P=-beta*W*Q*T
  value=(dv/P,(dv+bias*v0*bb*cos(phase)/e[t%4])/P)
  if t==target:raw=value
  g=.5+.5*cos(pi*(t*h-T)/tau);total+=g
  for k in range(2):weighted[k]+=g*value[k]
 return dict(raw=raw,smoothed=[x/total for x in weighted],speed=v,bias=bias,omega=params['omega'])
def calculate():
 rows=[]
 for n in (4,16,64,128):
  for L in (1280,2560,5120,10240):
   T=L/40.;X=c*2*pi*T/L
   for r in (1,2):
    mu=K0*eig(r,0.)[0]
    for s in (0.,.4,.6,.68,.70,.72,.75,.8,.9,.95):
     p=s*sqrt(mu/(W*(1-s*s)))
     G=.5*(sinc((1-s)*X)+sinc((1+s)*X))
     J=.5*(sinc((1-s)*X)-sinc((1+s)*X))
     for law in (0,1):
      forecast=[(1-2*s*s)*G+s*J,(1-s*s)*G] if not law else [(1-s*s)*(G-s*J)]*2
      rows.append(dict(n=n,L=L,r=r,s=s,p=p,law=law,forecast=forecast,**run(n,r,L,p,law,T)))
 control=[]
 for r in (1,2):
  for m in (2,4):
   p=2*pi*m/20.
   for law in (0,1):
    for T in (8,16):control.append(dict(r=r,m=m,law=law,T=T,value=run(1,r,20,p,law,T,True)))
 return dict(rows=rows,control=control,calibration=[[n,law,calibration(n,law,1e-4),calibration(n,law,5e-5)] for n in (4,16,64,128) for law in (0,1)])
if __name__=='__main__':
 Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
