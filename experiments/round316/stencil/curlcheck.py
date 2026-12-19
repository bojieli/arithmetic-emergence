import stencil,curl
from experiment import *
print('n worst_div worst_TTidentity worst_temporal max_parallel_j_perp max_jperp_sq max_parallel_TT')
for n in [4,8,16,32,64,128]:
 divs=[];errs=[];temp=[];trans=[];pure=[]
 for r in [0,1,2]:
  for e in [(1,2,3),(2,-3,1),(0,3,4),(2,2,1)]:
   e=mul(e,1/length(e))
   for tilted in (False,True):
    p=shell(n,r,plus(mul(e,.6),(.03,-.17,.11),float(tilted)),1)
    q=shell(n,r,e,1)
    k=plus(p,q,-1)
    d=skew(n,k);G=stencil.metric(n,k[1:]);a=ang(n,p);b=ang(n,q)
    T,_,A,j,_=core.kernel(r,0,1/n,a,mul(b,-1))
    C=curl.improvement(n,r,p,q)
    divs.append(length(div(d,C)));temp.append(length(C[0]))
    w=prod(((1+2*cos(t)+2*cos(2*t))/5)**2 for t in ang(n,k)[1:])*form(n,r,p,q)
    L=dot(d[1:],d[1:])
    for pol in (0,1):
     h=tt(d,pol)
     l=contract(h,mtx(lambda i,j:w*A[i][j]/(G[i]*G[j])))
     errs.append(abs(L*l+d[0]**2*contract(h,C)))
    if r==0 and not tilted:
     t=tuple(j[i]/G[i]for i in [1,2,3])
     trans.append(length(cross(t,d[1:]))/sqrt(L))
     k=shell(n,0,mul(e,.4),1)
     for pol in (0,1):
      h=tt(skew(n,k),pol)
      pure.append(abs(contract(h,add(F(n,r,p,plus(p,k),2),curl.improvement(n,r,p,plus(p,k))))))
 print(n,*['%.10g'%x for x in (max(divs),max(errs),max(temp),max(trans),max(trans)**2,max(pure))])
 assert max(divs+errs+temp)<1e-12
