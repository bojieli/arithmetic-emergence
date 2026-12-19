from predict import *
def measure(n,idx,m,l):
 d,a,b=dirs[idx]
 T=n*n*window
 q0=freq(n,0,mul(d,P))+freq(n,0,mul(d,K))
 hi=1-cos(angle/n)
 low=1;total=0j;diag=0j;single=0j;pos=0;worst=0
 for sg in (1,-1):
  k=shell(n,0,mul(d,K*sg),sg)
  sd=skew(n,k)[1:]
  v=mul(sd,1/length(sd))
  x=plus(a,v,-dot(v,a));x=mul(x,1/length(x))
  y=cross(v,x)
  x=(0,*x);y=(0,*y)
  h=mtx(lambda i,j:(y[i]*y[j]-x[i]*x[j])/sqrt(2))
  for t,wt in quad(m):
   u=t*hi
   for j in range(l):
    phi=2*pi*j/l
    r=plus(mul(a,cos(phi)),b,sin(phi))
    p=shell(n,0,mul(plus(mul(d,1-u),r,sqrt(u*(2-u))),P),1)
    sumvec=plus(p,k)
    f=contract(h,F(n,0,p,sumvec,2))
    w=freq(n,0,sumvec[1:]);z=-sumvec[0]
    D=den(n,0,sumvec)
    if sg==1:
     low=min(low,abs(D));pos+=int(D>0)
    ratio=sin(.8*z/n)/sin(.8*w/n)
    ans=read(n,T,(f/D,z,w,ratio),q0)
    weight=detector(u,phi,length0*n/c*P/.6)
    # Above detector() has a fixed .6 factor in its definition.
    total+=ans*wt*weight/l;single+=ans*wt/l
    diag+=ans*wt*detector(u,phi+pi/4,length0*n/c*P/.6)/l
 for func in (onshell,metric,cell,freq):func.cache_clear()
 return total,single,diag,low,pos
if __name__=='__main__':
 m,l=map(int,sys.argv[1:])
 pred=json.load(open(stencil.variant+'.json'))['pred']
 for idx in (0,1):
  theory=complex(*pred[idx][1:3])
  for n in (8,16,32,64,128):
   total,single,diag,low,pos=measure(n,idx,m,l)
   measured=total/predict(0.)
   print(idx,n,measured.real,measured.imag,abs(measured-1),abs(measured-theory),abs(single),abs(diag),low,pos,flush=True)
