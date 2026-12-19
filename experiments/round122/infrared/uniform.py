from math import *
from pathlib import Path
eta=1+.04*(.2*log(84.79318771573914)-.8)
D=25.20890894205035
g=[2/(1+eta),2*eta/(1+eta),2*eta/(1+eta),2/(1+eta)]
corrected=float(Path('c.txt').read_text().split()[-1])
with open('uniform.txt','w') as out:
 print('N c law omega static peak_5_periods peak_25_periods peak_100_periods',file=out)
 for N in [160,320,640,1280]:
  for c in (1,corrected):
   m=D*(c/N)**2
   x,y=1+eta-.04*m,1+1/eta-.04*m
   om=asin(sqrt((x+y-x*y)*(x+y+x*y))/2)/2
   eq=1/(m*N**3)
   for mod in (0,1):
    # Evolve r_n=m_n/g_n from its discrete flux. Removes cancellation of on-site terms.
    r=W=peak=0.
    peaks=[]
    for p in (5,25,100):
     i=0 if len(peaks)==0 else i
     while i<round(p*tau/om):
      W+=.04*g[i%4]**2*((1+mod*cos(i*om))/N**3-m*r)
      r+=W/(g[i%4]*g[(i+1)%4]);i+=1
      peak=max(peak,abs(r))
     peaks.append(peak/eq)
    print(N,c,mod,om,eq,*peaks,file=out)
