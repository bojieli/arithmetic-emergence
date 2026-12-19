from matrix import *
coeff=json.loads(Path('clocks.json').read_text())['coeff']
cell=[eig(r,0.)[0] for r in (0,1,2)]
def slope(law,r,p,sigma,local):
 ct,cx=coeff[law];C1=beta/alpha
 a=b=0.
 for j in range(-1024,1025):
  x=j/128.;k=p+sigma*x;v=c*c*k/sqrt(alpha*K0*cell[r]+c*c*k*k)
  w=math.exp(-x*x/2.)*v;a+=w;b+=w*(1-(v/c)**2)
 d=b/a
 return ct-cx+(C1*d if law else -C1)-local*cx*d
def state(n,r,m,L,law,d):
 k=K0/n**2;w=W-k;t=m*2*pi/L*.2/n
 lam=k*cell[r]+axial(t,k,w)
 E=k*(cell[r]+4*(.8*sin(t/2)**2+.2*sin(2*t)**2)) if law else lam
 if not r:E*=D(lam)**2
 aa,b,q,v=1.,0.,0.,1.
 for f,u in zip(fp,e):
  y=2+.04*(f-lam+2*d*u*E)
  aa,b,q,v=y*aa-q,y*b-v,aa,b
 theta=math.acos(.5*(aa+v));z=complex((cos(theta)-aa)/b,-sin(theta)/b)
 return theta,z
def launch(n,L,r,p,sigma,law,local,d):
 scale=math.exp(-local*coeff[law][1]*d)*L/(2*pi)
 out=[]
 for m in range(math.ceil((p-8*sigma)*scale),math.floor((p+8*sigma)*scale)+1):
  theta,z=state(n,r,m,L,law,d)
  a=math.exp(-.25*((m/scale-p)/sigma)**2)/sqrt(z.imag)
  out.append((m,theta,a,a*z))
 return out
def moment(bins,t):
 m=0j;w=0.
 for j,(_,theta,a,b) in enumerate(bins):
  u=cmath.exp(-1j*theta*t)
  w+=a*b.imag
  if j:m+=u.conjugate()*(a*y-b.conjugate()*x)
  x=a*u;y=b*u
 return m/(2j*w)
def observe(n,L,r,p,sigma,law,local,d):
 pulse=launch(n,L,r,p,sigma,law,local,d)
 z=moment(pulse,0);ct,cx=coeff[law]
 out=[]
 for T in (24,48):
  v=moment(pulse,round(T*n/.8));x=cmath.phase(v*z.conjugate())*L/(2*pi)
  out.append(dict(T=T,speed=x/T*math.exp((ct-cx)*d),dist=x,quality=min(abs(v),abs(z))))
 return out
def controls():
 for r in (0,1,2):
  for law in (0,1):
   for d in (-.0001,.0001):yield (4,128,r,1.35,.0625,law,1,d)
def calculate():
 rows=[]
 for r in (0,1,2):
  for law in (0,1):
   for p in (.65,1.35,2.4):
    for sigma in (.04,.0625):
     for local in (0,1):
      target=slope(law,r,p,sigma,local)
      for n in (4,16,64,128):
       for L in (512,1024):
        for d in (.0001,.00005):
         minus,plus=[observe(n,L,r,p,sigma,law,local,j) for j in (-d,d)]
         for a,b in zip(minus,plus):
          m=math.log(b['speed']/a['speed'])/(2*d)
          rows.append(dict(r=r,law=law,p=p,sigma=sigma,local=local,n=n,L=L,d=d,T=a['T'],quality=min(a['quality'],b['quality']),observed=m,target=target,error=m-target))
 return dict(rows=rows,check=[observe(*args)[0]['dist'] for args in controls()])
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
