from matrix import *
def factors(n,r,p,law):
 mu=eig(r,0.)[0] if r else 0.
 k=K0/n**2;w=W-k;t=p*.2/n
 lam=k*mu+axial(t,k,w)
 E=k*(mu+4*(.8*sin(t/2)**2+.2*sin(2*t)**2)) if law else lam
 if not r:E*=D(lam)**2
 return lam,E
def angle(pair,bias):
 lam,E=pair;aa,b,d,v=1.,0.,0.,1.
 for f,u in zip(fp,e):
  t=2+.04*(f-lam+2*bias*u*E)
  aa,b,d,v=t*aa-d,t*b-v,aa,b
 return math.acos(.5*(aa+v))
def poly(y):
 a=y[:]
 for j in range(1,len(a)):
  for i in range(len(a)-1,j-1,-1):a[i]=(a[i]-a[i-1])/j
 def get(z):
  p=a[-1];q=0.
  for j in range(len(a)-2,-1,-1):
   q=p+(z+4-j)*q;p=a[j]+(z+4-j)*p
  return p,q
 return get
def test(n,m,r,law,size):
 l=[factors(n,r,j*2*pi/size,law) for j in range(m-4,m+5)]
 out=[]
 for clock in (1,2):
  ref=factors(n,clock,0.,law)
  target=angle(l[4],0.)/angle(ref,0.)
  for d in ((.0001,.00005) if size==200 else (.0001,)):
   a=[]
   for sign in (-1,1):
    x=d*sign;clk=angle(ref,x);g=poly([angle(z,x)/clk for z in l])
    y=0.
    for _ in range(6):
     value,slope=g(y);y-=(value-target)/slope
    value,slope=g(y)
    assert abs(y)<4 and abs(value-target)<1e-10*target and slope>0.
    a.append((size/(2*(m+y)),2*(m+y)*slope,y))
   out.append(dict(clock=clock,size=size,d=d,bin=[z[2] for z in a],slopes=[math.log(a[1][j]/a[0][j])/(2*d) for j in (0,1)]))
 return out
def limit(chi,r,law):
 C=beta/alpha
 if chi==0.:return [C*law,0.]
 def f(y):
  a=chi*math.exp(y);t=matrix(4*W*sin(a/2)**2)[0]
  return math.log(t),0. if law else fast(a,r)
 d=.0001;b=f(-d);z=f(0.);p=f(d);t=(p[0]-b[0])/(2*d)
 dt=(p[0]+b[0]-2*z[0])/d**2;dc=(p[1]-b[1])/(2*d)
 B=(C-z[1])/t
 return [B,-(B*dt+dc)/t]
def calculate():
 rows=[]
 for n in (4,16,64,128):
  for label,m in [('smooth',20),('smooth',40),('smooth',80),('fixed',20*n),('fixed',40*n)]:
   for r in (0,1,2):
    for law in (0,1):
     rows.append(dict(n=n,label=label,m=m,r=r,law=law,forecast=limit(m*2*pi/(200*n) if label=='fixed' else 0.,r,law),obs=test(n,m,r,law,200)+test(n,2*m,r,law,400)))
 check=[]
 for r in (0,1,2):
  for m in ((0,1,2,4,6) if r else (1,2,4,6)):
   for law in (0,1):
    z,E=factors(1,r,2*pi*m/20,law)
    check.append(dict(r=r,m=m,law=law,v=eig(r,0.)[1],slope=matrix(z)[2]*E/z))
 return dict(rows=rows,check=check)
if __name__=='__main__':Path('predictions.json').write_text(json.dumps(calculate(),indent=2)+'\n')
