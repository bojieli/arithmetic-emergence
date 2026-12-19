from band import *
from math import exp,log,fsum
import json
@lru_cache(None)
def gauss(n):
 out=[]
 for i in range(n):
  z=cos(pi*(i+.75)/(n+.5))
  for _ in range(12):
   x,y=1.,z
   for j in range(2,n+1):x,y=y,((2*j-1)*z*y-(j-1)*x)/j
   d=n*(z*y-x)/(z*z-1)
   z-=y/d
   if abs(y/d)<2e-16:break
  out.append(((1+z)/2,1/((1-z*z)*d*d)))
 return out
def integrate(s,n=32):
 I=0;L=[0]*3;Q=[[0]*3 for _ in s]
 for x,w in gauss(n):
  y=x*x
  den=[1+(t-1)*y for t in s]
  v=2*w/sqrt(prod(den));I+=v
  a=[y/z for z in den]
  for i,p in enumerate(a):
   L[i]+=p*v
   for j,q in enumerate(a):Q[i][j]+=v*p*q
 return I,L,Q
def minimum(d,b):
 # Rescale away the large difference in optimal widths across control vertices
 scale=sum(d)/3/b
 y=[0]*3
 for it in range(30):
  S=[exp(x)for x in y]
  I,L,Q=integrate(S)
  r=[log(1.5*scale*b*s*s*l/a) for s,l,a in zip(S,L,d)]
  J=matrix(lambda i,j:2*int(i==j)-(.5+int(i==j))*S[j]*Q[i][j]/L[i])
  if max(map(abs,r))<1e-12:break
  for k in range(3):
   for i in range(3):
    if i==k:continue
    a=J[i][k]/J[k][k]
    J[i]=[x-a*z for x,z in zip(J[i],J[k])]
    r[i]-=a*r[k]
  y=[x-z/J[i][i]for i,(x,z)in enumerate(zip(y,r))]
 else:raise ValueError
 T=sum(a/s for a,s in zip(d,S))/scale**2
 V=-3*b*I/scale
 assert abs(2*T/V+1)<1e-10
 eig=spectrum(matrix(lambda i,j:J[i][j]*S[i]*L[i]))[0]
 assert min(eig)>0
 return [s*scale**2 for s in S],-T-V,max(map(abs,r)),min(eig)
def field(S,u,beta):
 # Schwinger integral differentiated with respect to propagation speed parameter
 def integral(b,f=0):
  total=0
  for x,w in gauss(64):
   y=x*x
   g=[1+(s-1)*y for s in S]
   a=(1-y)*sum(t*t/z for t,z in zip(u,g))
   den=1-b*b*a
   total+=2*w/sqrt(prod(g)*den)*(b*b*a/den if f else 1)
  return total
 I=integral(beta);J=integral(beta,1)
 db=1e-5
 d=(integral(beta+db)-integral(beta-db))*beta/(2*db)
 # independent direct polar quadrature in the eigenbasis of S
 K=P=0
 for x,w in gauss(32):
  z=2*x-1;r=sqrt(1-z*z)
  for j in range(80):
   a=tau*j/80;v=[r*cos(a),r*sin(a),z]
   t=(beta*dot(u,v))**2
   f=2*w/(80*(1-t)*sqrt(dot(S,[x*x for x in v])))
   K+=f;P+=f*2*t/(1-t)
 return J/I,max(abs(K-I),abs(P-J),abs(d-J))/I
def solve(r,n,axis,v0):
 e=1/n
 m,_,R,c=coeff(r,e,[0]*3)
 p=mul(unit(axis),m/c*v0/sqrt(1-v0*v0))
 w,v,H,c=coeff(r,e,p)
 u=unit(v)if v0 else unit(axis)
 beta=hypot(*v)/c
 gamma=1/sqrt(1-beta**2)
 a=m/(c*c)
 def shape(H,g,b):
  T=deform(u,g)
  d,O=spectrum(mm(mm(T,H),T))
  if min(d)<=0:return None
  W,E,err,curv=minimum(mul(d,a),b)
  U=[dot(x,u)for x in O]
  ll=dot(W,[x*x for x in U])
  return dict(width=W,energy=E,axis=U,ratio=sqrt(2*ll/(sum(W)-ll))/g,grad=err,mincurv=curv)
 rest=shape(R,1,1)
 out=dict(r=r,n=n,axis=axis,p=p,v0=v0,beta=beta,check=check(r,e,p),minH=min(spectrum(H)[0]))
 # reciprocal per-action sources from integrated tensor
 for name,g,C in [('tensor',gamma,(1-beta**2)**2),('instant',1,(1-beta**2)**2),('energy',gamma,1)]:
  obj=shape(H,g,(w/m)**2*g*C)
  if obj is None:continue
  obj['binding']=obj['energy']/rest['energy']*gamma
  obj['width_ratio']=obj['ratio']/rest['ratio']*gamma
  if name=='tensor':
   S=mm(mm(deform(obj['axis'],1/g),matrix(lambda i,j:obj['width'][i]*int(i==j))),deform(obj['axis'],1/g))
   vals,V=spectrum(S)
   obj['momentum'],obj['field_error']=field(vals,[dot(x,obj['axis'])for x in V],beta)
  out[name]=obj
 return out
def main():
 rows=[solve(r,n,x,v)for n in (8,32,128,512)for r in (1,2)for x in [(0,0,1),(1,0,0),(1,2,3)]for v in (.4,.8,.9)]
 for n in (8,32,128,512):
  a=[x for x in rows if x['n']==n and 'tensor'in x]
  print(n,len(a),max(x['check']for x in a),max(x['tensor']['field_error']for x in a))
  for law in ['tensor','instant','energy']:
   print(law,max(abs(x[law]['binding']-1)for x in a),max(abs(x[law]['width_ratio']-1)for x in a))
 Path('results.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':main()
