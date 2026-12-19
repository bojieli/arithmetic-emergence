from spectra import *
def delta(d,A,p,static=False):
 lam=K*band(-1)[0]/d**2+axial(d,p)
 def om(r,beta):return omega(d,lam,r,-A,beta,D('.001'),static,power=5)
 charged=om(2,1)
 neutral=om(-1,1)
 off=om(-1,0)
 vac=omega(d,lam,2,D(0),1,D('.001'),power=5)
 return (neutral-charged)/vac,(neutral-off)/vac
out=[]
for d in [1,2,4,8,16,32,64,128,256,4096]:
 for static in [False,True]:
  a=D('.001');b=D('.05')
  assert delta(d,a,D(0),static)[0]<0<delta(d,b,D(0),static)[0]
  for n in range(115):
   m=(a+b)/2
   if delta(d,m,D(0),static)[0]>0:b=m
   else:a=m
  err,x=delta(d,m,D(0),static)
  tilt,_=delta(d,m,D('.1'),static)
  out.append(dict(d=d,static=static,phi=-float(m),rest_error=float(err),sextic_shift=float(x),p1_shift=float(tilt)))
  if not static:print(out[-1])
Path('cancellation.json').write_text(json.dumps(out,indent=1))
