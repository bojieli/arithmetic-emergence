import csv
import numpy as np
from scipy.special import erfc,erfcx
from scipy.optimize import brentq
rows=list(csv.DictReader(open('values.csv')))
assert len(rows)==1440
def yukawa(sigma,m,D):
 a=sigma*m/np.sqrt(2)
 b=D/(np.sqrt(2)*sigma)
 minus=np.exp(-b*b)*erfcx(a-b) if a>=b else np.exp(a*a-m*D)*erfc(a-b)
 plus=np.exp(-b*b)*erfcx(a+b)
 return ((1+m*D)*minus+(m*D-1)*plus-4*b/np.sqrt(np.pi)*np.exp(-b*b))/2
def direct(L,sigma,h,m):
 # Finite modal sum with no heat parameter and exact unscaled seven-step coefficients.
 k=2*np.pi/L*np.arange(1+int(np.ceil(10*L/(2*np.pi*sigma))))
 q=h*k
 u=2-2*np.cos(5*q)
 M=sum(a*(1-np.cos(q*j)) for a,j in zip([73920,13860,-9240,-2464,2016,264,-231],[1,4,6,9,11,14,16]))/312500
 lam=M+(u/25+u*u/300)/h**2
 w=2*np.exp(-.5*(k*sigma)**2)/L
 w[0]*=.5
 plane=w[:,None]*w
 denom=lam[:,None]+lam+m*m
 transverse=np.array([np.sum(plane/(denom+v)) for v in lam[1:]])
 r=np.array([64,128,160,240])
 weight=w[1:]*transverse
 kernel=np.sin(r[:,None]*k[None,1:])
 return np.stack((kernel@(weight*np.sin(q[1:])/h),kernel@(weight*k[1:])),axis=1)*(4*np.pi*r[:,None]**2)
re=[]
for row in rows:
 s,m,r=map(float,(row['sigma'],row['mass'],row['D']))
 v=yukawa(s,m,r)
 ref=float(row['continuum_free'])
 if ref>1e-95:re.append(abs(v/ref-1))
print('maximum relative disagreement between positive integral and closed form for free-space force',max(re))
assert max(re)<1e-9
for s in [8,16]:
 cutoff=brentq(lambda mu:yukawa(s,mu,160)/yukawa(s,0,160)-.90,0,1/256,xtol=1e-15)
 print('sigma',s,'free-space 90% cutoff at D=160',cutoff,'ratio at μ=1',yukawa(s,1,160)/yukawa(s,0,160))
de=[]
for sigma in [8,16]:
 for h in [1.,1/16]:
    for m in [0,1/256,1/32,1]:
       expected=direct(1024,sigma,h,m)
       v=np.array([[float(row[c]) for c in ['centered','spectral']] for row in rows if float(row['L'])==1024 and float(row['mass'])==m and float(row['sigma'])==sigma and float(row['h'])==h])
       de.extend(abs(expected-v).ravel())
print('direct modal entries',len(de),'max normalized discrepancy',max(de))
assert len(de)==128 and max(de)<1e-9
