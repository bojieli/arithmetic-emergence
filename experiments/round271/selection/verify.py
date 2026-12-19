from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round268'/'alias'))
from run import *
Q=.4
def overlap(r,m,a):
 if r==2:
  t=(sqrt(5)-1)/4
  return (5*t*t*(m==0)+t*(1-t)*(1+exp(1j*tau*m*3*a/5))+(1-t)**2*(a==0))/(1+4*t*t)
 # Use shape of Perron vector determined by adjacency eigenvalue at origin.
 L=4-cell(1,0.,0.)[0][0]
 x=(L-2)/2;y=x/(L-1-2*cos(2*tau/5))
 u=[1,x,y,y,x]
 return sum(z*u[(j+a)%5]*exp(-1j*tau*m*j/5)for j,z in enumerate(u))/sum(t*t for t in u)
def kin2(r,a,b,v):
 mass=mass2(r,0)+mu(b)
 E0=sqrt(mass+.25*Q*Q)
 return mass,v*E0/sqrt(1-v*v)
def cont2(r,m,a,b,v):
 g,P=kin2(r,a,b,v);B=g-.25*mu(2*b)
 L=Q*Q+mu(m)+mu(a)+mu(2*b)
 p=P**2;F=abs(overlap(r,m,a))**2
 raw=(B+p)**2 if b else B**2-Q*Q*p
 return F*raw/L,F*(raw/L+B+p)
def actual(r,m,a,b,v,n):
 e=1/n;h=.2*e;_,P=kin2(r,a,b,v)
 x=mode(r,0,e,(.5*h*Q/c,tau*a/5,h*P/c+tau*b/5))
 y=mode(r,0,e,(-.5*h*Q/c,0.,h*P/c-tau*b/5))
 U,d,g,s,_=vertex(r,0,e,x,y,m,True)
 V,j,_,_,_=vertex(r,0,e,y,x,-m,True)
 assert s>0 and max(abs(k+l)for k,l in zip(d,j))<1e-10
 div=max(hypot(*(abs(sum(d[i]*T[i][j] for i in I))for j in I))/(hypot(*d)*norm4(T)) for T in U)
 def amp(T,W):
  A=field(T,g,s)
  t=sum(A[i][j]*W[i][j] for i in I for j in I)
  assert abs(t.imag)<1e-8
  return t.real
 u,v=amp(U[0],V[0]),amp(U[1],V[1])
 weight=filt(h*Q/c+tau*m/5)*filt(tau*a/5)*filt(tau*2*b/5)
 return u,v,v*weight,v*weight**2,div
def emit(out,*cols):
 print(*(f'{x:.11g}' if isinstance(x,float) else x for x in cols),file=out)
for r in (1,2):
 err=0;fmin=1.
 for m in M:
  for a in M:
   expected=abs(overlap(r,m,a))
   direct=abs(ff(r,0,(0,0,tau*a/5,0),(0.,)*4,m))
   err=max(err,abs(expected-direct))
   fmin=min(fmin,expected)
 print('cell',r,'min_abs %.11g max_error %.5g'%(fmin,err))
 assert err<1.e-12
with open('shifts.txt','w') as out:
 print('m a b 2b_mod5 F_abs2 rest_corrected boosted_corrected change n512_rest n512_boost',file=out)
 for n in (8,32,128,512,2048,4096):
  grouped={};worst=[0.]*5; signs=0;seen=set();low=[100.]*4
  for m in M:
   for a in M:
    for b in M:
     tag=(m%5,a%5,2*b%5)
     S=any(tag)
     if S:seen.add(tag)
     rows=[];calc=[]
     for v in (0.,.8):
      u,t=cont2(2,m,a,b,v)
      row=actual(2,m,a,b,v,n)
      rows.append(row[1]);calc.append(t)
      grouped[a,b,v]=grouped.get((a,b,v),0.)+row[1]-t
      worst=list(map(max,worst,[abs(u-row[0]),abs(t-row[1]),abs(row[2])*S,abs(row[3])*S,row[4]]))
     delta=calc[1]-calc[0];actual_delta=rows[1]-rows[0]
     if S:
      low=list(map(min,low,[calc[0],delta,rows[0],actual_delta]))
      signs+=actual_delta>0
     else:
      assert abs(delta)<1e-12
     if n==512:
      emit(out,m,a,b,tag[2],abs(overlap(2,m,a))**2,*calc,delta,*rows)
  print('n',n,'count',len(seen),'increases',signs,'min_rest_delta_limit_then_finite',*['%.9g'%x for x in low])
  print('max_err_original_corrected max_shift_box_autocorr max_div',*['%.7g'%x for x in worst])
  print('max_m_summed_error %.9g'%max(map(abs,grouped.values())))
  assert len(seen)==124 and min(low[:2])>0 and worst[4]<1e-6
  if n==512:assert signs==124
  if n==4096:assert signs==124 and max(worst)<1e-4
